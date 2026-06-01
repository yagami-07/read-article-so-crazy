# Extraction Schema

Use this schema as the source of truth for literature reading notes.

## Required Article Fields

- `id`: Stable short identifier, such as `A001`.
- `title`: Original article title.
- `authors`: Author string or list.
- `year`: Publication year.
- `source`: Journal, conference, book, thesis, or repository.
- `doi_or_url`: DOI, URL, or `未标明`.
- `abstract`: Faithful abstract from the article; mark translated text as `译文`.
- `keywords`: Author keywords, separated as a list when possible.
- `research_questions`: Explicit questions, hypotheses, objectives, or `未标明`.
- `research_methods`: Methods, data, sample, materials, and analytical tools.
- `research_route`: The article's actual reasoning path from problem to evidence to conclusion.
- `research_framework`: Theory, model, variables, concepts, dimensions, or analytical framework.
- `findings_or_conclusions`: Main findings and conclusions.
- `references`: Reference list text or structured entries.
- `verification_status`: `已核对`, `部分核对`, or `待核对`.
- `verification_notes`: Short notes on uncertainty, missing evidence, OCR problems, or access limits.
- `evidence`: Object mapping field names to page numbers, section names, quotes, or source anchors.

## Optional Fields

- `language`
- `publication_type`
- `discipline`
- `data_source`
- `sample`
- `theoretical_basis`
- `limitations`
- `future_research`
- `reading_value`
- `user_tags`

## JSON Shape

```json
{
  "project": "博士文献阅读整理",
  "articles": [
    {
      "id": "A001",
      "title": "Original Title",
      "authors": "Author A; Author B",
      "year": "2025",
      "source": "Journal Name",
      "doi_or_url": "10.xxxx/example",
      "abstract": "摘要原文或译文...",
      "keywords": ["keyword 1", "keyword 2"],
      "research_questions": "本文关注...",
      "research_methods": "采用...",
      "research_route": "从...出发，经过...，最后...",
      "research_framework": "基于...理论，围绕...维度展开。",
      "findings_or_conclusions": "研究发现...",
      "references": ["Reference 1", "Reference 2"],
      "verification_status": "部分核对",
      "verification_notes": "方法部分已核对；参考文献需人工复查。",
      "evidence": {
        "abstract": "Abstract section",
        "research_methods": "Methods section, pp. 5-7"
      }
    }
  ]
}
```

## Verification Rules

- If a field is copied from the paper, retain wording and record where it came from.
- If a field is summarized, keep it faithful and record the source section.
- If a field is inferred, say `根据正文推断，需人工核对`.
- If the source does not contain the field, write `未标明`.
- If PDF text extraction is unreliable, record `OCR/版面导致需人工核对`.
