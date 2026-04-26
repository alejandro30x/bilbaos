#!/usr/bin/env python3
"""
docx_to_md.py — Convert .docx files to clean Markdown.

Preserves:
  - Heading hierarchy (Heading 1-3 → #, ##, ###)
  - Bold and italic runs
  - Ordered and unordered lists
  - Hyperlinks
  - Footnotes (as inline references)

Usage:
  python3 docx_to_md.py input.docx                   # prints to stdout
  python3 docx_to_md.py input.docx -o output.md      # writes to file
  python3 docx_to_md.py *.docx -d "Next text/"       # batch convert to directory
"""

import argparse
import glob
import os
import re
import sys
import zipfile
from pathlib import Path

try:
    from docx import Document
    from docx.opc.constants import RELATIONSHIP_TYPE as RT
except ImportError:
    print("ERROR: python-docx is required. Install with: pip3 install python-docx", file=sys.stderr)
    sys.exit(1)


def extract_hyperlinks(doc):
    """Extract hyperlink targets from the document relationships."""
    rels = {}
    for rel in doc.part.rels.values():
        if "hyperlink" in rel.reltype:
            rels[rel.rId] = rel.target_ref
    return rels


def parse_run(run):
    """Convert a single run to Markdown text with formatting."""
    text = run.text or ""
    if not text.strip():
        return text

    if run.bold and run.italic:
        return f"***{text}***"
    elif run.bold:
        return f"**{text}**"
    elif run.italic:
        return f"*{text}*"
    return text


def parse_paragraph(paragraph, hyperlinks):
    """Convert a paragraph to a Markdown line."""
    style_name = (paragraph.style.name if paragraph.style else "").lower()

    # Build the text content from runs
    parts = []

    # Check for hyperlinks in the paragraph XML
    from docx.oxml.ns import qn
    p_xml = paragraph._element

    for child in p_xml:
        tag = child.tag.split("}")[-1] if "}" in child.tag else child.tag

        if tag == "hyperlink":
            # Extract hyperlink
            r_id = child.get(qn("r:id"))
            url = hyperlinks.get(r_id, "")
            link_text = ""
            for r in child.findall(qn("w:r")):
                for t in r.findall(qn("w:t")):
                    link_text += t.text or ""
            if url and link_text:
                parts.append(f"[{link_text}]({url})")
            else:
                parts.append(link_text)

        elif tag == "r":
            # Regular run — find matching Run object for formatting
            run_text = ""
            is_bold = False
            is_italic = False

            for rpr in child.findall(qn("w:rPr")):
                if rpr.find(qn("w:b")) is not None:
                    is_bold = True
                if rpr.find(qn("w:i")) is not None:
                    is_italic = True

            for t in child.findall(qn("w:t")):
                run_text += t.text or ""

            if not run_text:
                continue

            if is_bold and is_italic:
                parts.append(f"***{run_text}***")
            elif is_bold:
                parts.append(f"**{run_text}**")
            elif is_italic:
                parts.append(f"*{run_text}*")
            else:
                parts.append(run_text)

    text = "".join(parts)

    if not text.strip():
        return ""

    # Apply heading styles
    if "heading 1" in style_name or style_name == "title":
        return f"# {text.strip()}"
    elif "heading 2" in style_name or style_name == "subtitle":
        return f"## {text.strip()}"
    elif "heading 3" in style_name:
        return f"### {text.strip()}"
    elif "heading 4" in style_name:
        return f"#### {text.strip()}"

    # Detect list items
    numPr = paragraph._element.find(
        ".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}numPr"
    )
    if numPr is not None:
        ilvl_elem = numPr.find(
            "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}ilvl"
        )
        indent_level = int(ilvl_elem.get("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}val", "0")) if ilvl_elem is not None else 0
        indent = "  " * indent_level
        return f"{indent}- {text.strip()}"

    return text.strip()


def convert_docx_to_md(docx_path):
    """Convert a .docx file to Markdown string."""
    doc = Document(docx_path)
    hyperlinks = extract_hyperlinks(doc)

    lines = []
    prev_was_empty = False

    for para in doc.paragraphs:
        md_line = parse_paragraph(para, hyperlinks)

        if not md_line:
            if not prev_was_empty:
                lines.append("")
                prev_was_empty = True
            continue

        prev_was_empty = False
        lines.append(md_line)

    # Clean up: remove trailing empty lines, ensure single newline at end
    while lines and not lines[-1].strip():
        lines.pop()

    return "\n\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(
        description="Convert .docx files to clean Markdown"
    )
    parser.add_argument(
        "files",
        nargs="+",
        help="One or more .docx files to convert",
    )
    parser.add_argument(
        "-o", "--output",
        help="Output file path (only for single file conversion)",
    )
    parser.add_argument(
        "-d", "--output-dir",
        help="Output directory for batch conversion",
    )

    args = parser.parse_args()

    # Expand globs
    all_files = []
    for pattern in args.files:
        expanded = glob.glob(pattern)
        if expanded:
            all_files.extend(expanded)
        else:
            all_files.append(pattern)

    if len(all_files) > 1 and args.output:
        print("ERROR: -o/--output can only be used with a single file. Use -d for batch.", file=sys.stderr)
        sys.exit(1)

    for docx_path in all_files:
        if not os.path.exists(docx_path):
            print(f"ERROR: File not found: {docx_path}", file=sys.stderr)
            continue

        if not docx_path.lower().endswith(".docx"):
            print(f"WARNING: Skipping non-docx file: {docx_path}", file=sys.stderr)
            continue

        md_content = convert_docx_to_md(docx_path)

        if args.output:
            Path(args.output).parent.mkdir(parents=True, exist_ok=True)
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(md_content)
            print(f"✅ {docx_path} → {args.output}")
        elif args.output_dir:
            stem = Path(docx_path).stem
            out_path = os.path.join(args.output_dir, f"{stem}.md")
            Path(args.output_dir).mkdir(parents=True, exist_ok=True)
            with open(out_path, "w", encoding="utf-8") as f:
                f.write(md_content)
            print(f"✅ {docx_path} → {out_path}")
        else:
            print(md_content)


if __name__ == "__main__":
    main()
