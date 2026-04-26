---
description: Convert .docx files to clean Markdown format
---

# Convert DOCX to Markdown

This workflow converts `.docx` files to clean Markdown, preserving headings, bold/italic formatting, hyperlinks, and list structure.

## Steps

1. Identify the `.docx` file(s) the user wants to convert. They may specify a filename or say "all docx files."

2. Run the conversion script:

// turbo
```bash
# Single file (output to Next text/)
python3 scripts/docx_to_md.py "<filename>.docx" -d "Next text/"

# All .docx files in the repo root
python3 scripts/docx_to_md.py *.docx -d "Next text/"

# Single file with custom output path
python3 scripts/docx_to_md.py "<filename>.docx" -o "<output_path>.md"
```

3. Verify the output by reading the generated `.md` file and confirming:
   - Headings are properly converted (# ## ### etc.)
   - Bold and italic formatting is preserved
   - Hyperlinks are in `[text](url)` format
   - Lists use `-` markers
   - No raw XML or encoding artifacts remain

4. Report back to the user with the converted file path(s).

## Notes
- The script requires `python-docx` (`pip3 install python-docx`)
- Source `.docx` files remain untouched
- Output uses double-newline paragraph separation for clean Markdown rendering
