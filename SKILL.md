---
name: read-article-so-crazy
description: Literature-reading assistant for doctoral students who do not use Zotero or other reference managers. Use when Codex needs to organize papers, PDFs, DOIs, bibliographies, or article lists into verified reading notes, extracting abstracts, keywords, research methods, research route, research framework, research questions, conclusions, and references, then exporting checked results to Excel, Word, or PDF.
---

# Read Article So Crazy

## Purpose

Help doctoral students turn papers into verified structured reading notes. Prioritize fidelity to the source text over fluent paraphrase: every extracted item must be traceable to the paper, marked uncertain when evidence is weak, and checked before creating final Excel, Word, or PDF outputs.

## Workflow

1. Collect source materials:
   - Accept PDFs, DOCX files, article URLs, DOIs, citation lists, folders of papers, or pasted bibliographic information.
   - If only a title or DOI is provided, search or ask for the paper only when access is required and not available locally.
   - Keep one record per paper.

2. Extract evidence before summarizing:
   - Read title, authors, year, journal/conference, abstract, keywords, introduction, methods, results/findings, conclusion, and references.
   - Use OCR or PDF text extraction when needed.
   - Do not invent missing fields. Use `未标明` when a field is absent from the source and `需人工核对` when extraction is uncertain.

3. Build the structured note:
   - Follow `references/extraction-schema.md` for field names, evidence rules, and JSON shape.
   - Separate original-source content from analyst interpretation.
   - Keep the abstract faithful to the paper. If translating, label it as translation.
   - Express research route as the paper's actual logical path, not a generic IMRaD outline.
   - Express research framework as theories, variables, concepts, dimensions, model, or analytical levels used by the article.

4. Verify before final export:
   - Re-check each filled field against source pages or sections.
   - Mark unresolved ambiguities in `verification_notes`.
   - Include an `evidence` object with page/section anchors whenever available.
   - Ask the user to confirm or provide missing files only when source content is inaccessible or legally unavailable.

5. Export:
   - Save the verified records as JSON.
   - Use `scripts/export_literature_notes.py` to generate `.xlsx`, `.docx`, and `.pdf` from the JSON when requested.
   - If an export dependency is missing, explain which package is needed rather than silently producing an incomplete file.

## Output Standards

- Write outputs in Chinese unless the user asks otherwise.
- Preserve original titles, author names, keywords, and references exactly where possible.
- Use concise academic prose; avoid promotional language.
- Keep direct quotations short and cite page or section anchors.
- Never treat an LLM guess as verified content.
- For each paper, include a final status: `已核对`, `部分核对`, or `待核对`.

## Recommended Files

Use these deliverables for multi-paper tasks:

- `literature_notes.json`: source-of-truth structured records.
- `literature_notes.xlsx`: spreadsheet for scanning and filtering.
- `literature_notes.docx`: readable report with one section per article.
- `literature_notes.pdf`: fixed-layout review copy.
- `verification_log.md`: brief notes on inaccessible pages, OCR issues, or fields needing human confirmation.

## Script Usage

Run the exporter from the skill folder or pass absolute paths:

```bash
python scripts/export_literature_notes.py literature_notes.json --out-dir outputs --formats xlsx docx pdf
```

The JSON input must be a list of article objects or an object with an `articles` list. See `references/extraction-schema.md` for the expected fields.
