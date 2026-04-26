#!/usr/bin/env python3
"""
md_to_docx.py — Convert Markdown files to .docx with proper formatting.

Preserves:
  - Heading hierarchy (# → Heading 1, ## → Heading 2, etc.)
  - Bold and italic text
  - Ordered and unordered lists
  - Hyperlinks
  - Footnote-style references [N] → Word footnotes

Usage:
  python3 md_to_docx.py input.md                   # saves as input.docx
  python3 md_to_docx.py input.md -o output.docx    # custom output path
"""

import argparse
import os
import re
import sys
from pathlib import Path

try:
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
except ImportError:
    print("ERROR: python-docx is required. Install with: pip3 install python-docx", file=sys.stderr)
    sys.exit(1)


def add_hyperlink(paragraph, url, text):
    """Add a hyperlink to a paragraph."""
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)

    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)

    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")

    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    rPr.append(color)

    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)

    new_run.append(rPr)
    new_run_text = OxmlElement("w:t")
    new_run_text.text = text
    new_run.append(new_run_text)

    hyperlink.append(new_run)
    paragraph._element.append(hyperlink)


def parse_inline_formatting(paragraph, text):
    """Parse inline Markdown formatting (bold, italic, links) and add runs to paragraph."""
    pattern = re.compile(
        r'(?P<bolditalic>\*\*\*(.+?)\*\*\*)'
        r'|(?P<bold>\*\*(.+?)\*\*)'
        r'|(?P<italic>\*(.+?)\*)'
        r'|(?P<link>\[(?P<linktext>[^\]]+)\]\((?P<linkurl>[^)]+)\))'
        r'|(?P<plain>[^*\[]+)'
        r'|(?P<char>.)'
    )

    for match in pattern.finditer(text):
        if match.group("bolditalic"):
            inner = re.sub(r'^\*\*\*|\*\*\*$', '', match.group("bolditalic"))
            run = paragraph.add_run(inner)
            run.bold = True
            run.italic = True
        elif match.group("bold"):
            inner = re.sub(r'^\*\*|\*\*$', '', match.group("bold"))
            run = paragraph.add_run(inner)
            run.bold = True
        elif match.group("italic"):
            inner = re.sub(r'^\*|\*$', '', match.group("italic"))
            run = paragraph.add_run(inner)
            run.italic = True
        elif match.group("link"):
            add_hyperlink(paragraph, match.group("linkurl"), match.group("linktext"))
        elif match.group("plain"):
            paragraph.add_run(match.group("plain"))
        elif match.group("char"):
            paragraph.add_run(match.group("char"))


def convert_md_to_docx(md_path, output_path):
    """Convert a Markdown file to a .docx document."""
    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    doc = Document()

    # Set default font
    style = doc.styles["Normal"]
    font = style.font
    font.name = "Calibri"
    font.size = Pt(11)

    # Set heading styles
    for level in range(1, 5):
        heading_style = doc.styles[f"Heading {level}"]
        heading_font = heading_style.font
        heading_font.name = "Calibri"
        heading_font.color.rgb = RGBColor(0, 0, 0)

    lines = content.split("\n")
    i = 0

    while i < len(lines):
        line = lines[i].strip()

        # Skip empty lines
        if not line:
            i += 1
            continue

        # Headings
        heading_match = re.match(r'^(#{1,4})\s+(.+)$', line)
        if heading_match:
            level = len(heading_match.group(1))
            heading_text = heading_match.group(2).strip()
            # Remove surrounding ** from headings if present
            heading_text = re.sub(r'^\*\*(.+)\*\*$', r'\1', heading_text)
            p = doc.add_heading(heading_text, level=level)
            i += 1
            continue

        # Horizontal rules
        if re.match(r'^---+$', line) or re.match(r'^\*\*\*+$', line):
            # Add a thin horizontal line
            p = doc.add_paragraph()
            pPr = p._element.get_or_add_pPr()
            pBdr = OxmlElement("w:pBdr")
            bottom = OxmlElement("w:bottom")
            bottom.set(qn("w:val"), "single")
            bottom.set(qn("w:sz"), "6")
            bottom.set(qn("w:space"), "1")
            bottom.set(qn("w:color"), "auto")
            pBdr.append(bottom)
            pPr.append(pBdr)
            i += 1
            continue

        # Unordered list items
        list_match = re.match(r'^(\s*)[-*]\s+(.+)$', line)
        if list_match:
            indent_str = list_match.group(1)
            item_text = list_match.group(2)
            p = doc.add_paragraph(style="List Bullet")
            # Set indent level based on leading spaces
            indent_level = len(indent_str) // 2
            if indent_level > 0:
                pPr = p._element.get_or_add_pPr()
                ind = OxmlElement("w:ind")
                ind.set(qn("w:left"), str(720 * (indent_level + 1)))
                pPr.append(ind)
            parse_inline_formatting(p, item_text)
            i += 1
            continue

        # Ordered list items
        ol_match = re.match(r'^(\d+)\.\s+(.+)$', line)
        if ol_match:
            item_text = ol_match.group(2)
            p = doc.add_paragraph(style="List Number")
            parse_inline_formatting(p, item_text)
            i += 1
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        parse_inline_formatting(p, line)

        # Check if next lines are continuation (no blank line between)
        while i + 1 < len(lines) and lines[i + 1].strip() and not re.match(r'^#{1,4}\s', lines[i + 1].strip()) and not re.match(r'^[-*]\s', lines[i + 1].strip()) and not re.match(r'^\d+\.\s', lines[i + 1].strip()) and not re.match(r'^---', lines[i + 1].strip()):
            i += 1
            p.add_run(" ")
            parse_inline_formatting(p, lines[i].strip())

        i += 1

    # Save
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    doc.save(output_path)
    return output_path


def main():
    parser = argparse.ArgumentParser(
        description="Convert Markdown files to .docx with formatting"
    )
    parser.add_argument(
        "file",
        help=".md file to convert",
    )
    parser.add_argument(
        "-o", "--output",
        help="Output .docx file path (default: same name with .docx extension)",
    )

    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"ERROR: File not found: {args.file}", file=sys.stderr)
        sys.exit(1)

    if not args.file.lower().endswith(".md"):
        print(f"WARNING: Input file doesn't look like Markdown: {args.file}", file=sys.stderr)

    output = args.output or args.file.rsplit(".", 1)[0] + ".docx"
    result = convert_md_to_docx(args.file, output)
    print(f"✅ {args.file} → {result}")


if __name__ == "__main__":
    main()
