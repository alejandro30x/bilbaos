---
description: Optimize Substack article content against Master Prompt rules — audit, fix, and export
---

# Optimize Content

This workflow takes a draft article (`.md` or `.docx`), audits it against all Master Prompt rules, produces an audit report, generates a revised draft, and exports to `.docx`.

## Prerequisites
- `Master Prompt - Andrés Bilbao.md` in repo root (the style bible)
- `.agents/workflows/audit_rules.md` (codified checklist)
- `scripts/docx_to_md.py` for `.docx` input
- `scripts/md_to_docx.py` for `.docx` export

## Steps

### Step 1: Prepare the input

If the user provides a `.docx` file, convert it to `.md` first:

// turbo
```bash
python3 scripts/docx_to_md.py "<filename>.docx" -d "Next text/"
```

If the input is already `.md`, proceed directly.

### Step 2: Read the reference files

Read the following files to load all rules and context:

1. Read `Master Prompt - Andrés Bilbao.md` — the full style guide
2. Read `.agents/workflows/audit_rules.md` — the codified checklist with 16 rule categories
3. Read the draft article to optimize

### Step 3: Run the audit

Go through the draft **paragraph by paragraph** and check against every rule category in `audit_rules.md`. For each violation found, record:

- **Rule category** (e.g., "2. LinkedIn-style chopped sentences")
- **Line number(s)** in the original draft
- **Quoted text** that violates the rule
- **Specific suggestion** for how to fix it

Also check these aggregate requirements:
- Word count ≥ 1,000 words
- ≥ 3 concrete examples with real names
- Conceptual (not generic) section headers
- No reflective questions at the end
- Number/currency formatting compliance
- Strategic bold usage (1-2 per section, not excessive)
- At least one concrete narrative thread running through the article
- People introduced with specific memorable detail

### Step 4: Produce the audit report

Create a Markdown artifact with the audit results structured as:

```markdown
# Audit Report: [Article Title]

## Summary
- X violations found across Y categories
- Word count: N words (✅/❌)
- Concrete examples: N (✅/❌)

## Violations

### ❌ [Rule Category Name]
**Line N:** "quoted text"
💡 Suggestion: [specific fix]

### ✅ [Rule Category Name]
No violations found.

## Revised Draft Location
`Next text/[filename] - Optimized.md`
```

### Step 5: Generate the revised draft

Apply all fixes from the audit to produce a clean revised draft. Save as:
- `Next text/<original filename> - Optimized.md`

When fixing, follow these principles:
- Preserve the author's voice and ideas — only fix rule violations
- When combining chopped sentences, maintain the original meaning
- When removing binary structures, rewrite linearly without losing the insight
- When fixing Spanglish, use the mandatory replacement list
- When fixing number formatting, follow the exact rules (0-9 in words, 10+ in digits, US$ format)
- Do NOT add content that wasn't there — only restructure and clean

### Step 6: Export to .docx

// turbo
```bash
python3 scripts/md_to_docx.py "Next text/<filename> - Optimized.md" -o "Next text/<filename> - Optimized.docx"
```

### Step 7: Report to user

Present:
1. Summary of the audit (how many violations, what categories)
2. Link to the full audit report artifact
3. Link to the optimized `.md` file
4. Link to the exported `.docx` file
5. Ask if the user wants to review or adjust anything

## Founder Stories & Interview Articles

When the article is a founder profile or interview piece (e.g., Multiplicadoras series, guest spotlights):

- **Go straight to the founder.** The opening paragraph should introduce the protagonist directly with a concrete, memorable detail — age, a habit, a quote, a biographical fact. Do NOT open with Andrés's first-person reflection, setup, or how the conversation came about.
  - ❌ "Hace unas semanas me senté con Valentina..." / "Cuando conocí a Valentina..."
  - ✅ "Valentina Ponce de León tiene 25 años, ocho gran daneses, y una convicción que..." — straight into who she is and why she matters.
- **Andrés's voice appears as narrator, not protagonist.** He can frame transitions, add brief analytical context, or connect the founder's ideas to broader patterns. But the gravity of the article stays on the founder's words, decisions, and trajectory.
- **Quotes carry the weight.** Use the founder's direct quotes as the backbone of each section. Andrés's observations serve the quotes, not the other way around.
- **Flag any first-person Andrés intros in the audit.** If the draft opens with "yo", "me", "mi experiencia" or any Andrés-centric framing before introducing the founder, flag it as a violation.

## Notes

- The workflow accepts the article as a file path or by the user pasting content directly
- If the user says "optimize this" while they have a file open, use the active document
- The audit is strict — it flags everything. The user decides what to actually change.
- For articles about guests/interviews, pay special attention to Rule 11 (voice) — the focus must be on the guest's ideas, not Andrés's emotional reactions.
- For founder stories, also check the "Founder Stories" section above — the article must open with the founder, not with Andrés.
