#!/usr/bin/env python3
"""Export verified literature notes JSON to XLSX, DOCX, and PDF."""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path
from typing import Any, Iterable


FIELDS = [
    ("id", "编号"),
    ("title", "题名"),
    ("authors", "作者"),
    ("year", "年份"),
    ("source", "来源"),
    ("doi_or_url", "DOI/URL"),
    ("abstract", "摘要"),
    ("keywords", "关键词"),
    ("research_questions", "研究问题"),
    ("research_methods", "研究方法"),
    ("research_route", "研究路径"),
    ("research_framework", "研究框架"),
    ("findings_or_conclusions", "研究结论"),
    ("references", "参考文献"),
    ("verification_status", "核对状态"),
    ("verification_notes", "核对说明"),
]


def normalize_value(value: Any) -> str:
    if value is None:
        return ""
    if isinstance(value, list):
        return "\n".join(normalize_value(item) for item in value)
    if isinstance(value, dict):
        return json.dumps(value, ensure_ascii=False, indent=2)
    return str(value)


def load_articles(path: Path) -> list[dict[str, Any]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        articles = data.get("articles")
    else:
        articles = data
    if not isinstance(articles, list):
        raise ValueError("JSON must be a list or an object with an 'articles' list.")
    clean_articles = []
    for index, article in enumerate(articles, start=1):
        if not isinstance(article, dict):
            raise ValueError(f"Article #{index} must be an object.")
        article = dict(article)
        article.setdefault("id", f"A{index:03d}")
        clean_articles.append(article)
    return clean_articles


def require_module(module_name: str, package_hint: str):
    try:
        return __import__(module_name)
    except ImportError as exc:
        raise RuntimeError(
            f"Missing dependency '{package_hint}'. Install it or run in an environment that provides it."
        ) from exc


def export_xlsx(articles: list[dict[str, Any]], output_path: Path) -> None:
    openpyxl = require_module("openpyxl", "openpyxl")
    Workbook = openpyxl.Workbook
    Alignment = openpyxl.styles.Alignment
    Font = openpyxl.styles.Font

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Literature Notes"
    sheet.append([label for _, label in FIELDS])
    for cell in sheet[1]:
        cell.font = Font(bold=True)
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    for article in articles:
        sheet.append([normalize_value(article.get(key, "")) for key, _ in FIELDS])
    for column in sheet.columns:
        max_len = max(len(str(cell.value or "")) for cell in column)
        sheet.column_dimensions[column[0].column_letter].width = min(max(max_len + 2, 12), 48)
        for cell in column:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    workbook.save(output_path)


def export_docx(articles: list[dict[str, Any]], output_path: Path) -> None:
    docx = require_module("docx", "python-docx")
    Document = docx.Document

    document = Document()
    document.add_heading("文献阅读整理表", level=1)
    for article in articles:
        heading = f"{article.get('id', '')} {article.get('title', '未命名文献')}".strip()
        document.add_heading(heading, level=2)
        table = document.add_table(rows=1, cols=2)
        table.style = "Table Grid"
        table.rows[0].cells[0].text = "字段"
        table.rows[0].cells[1].text = "内容"
        for key, label in FIELDS[1:]:
            row = table.add_row().cells
            row[0].text = label
            row[1].text = normalize_value(article.get(key, ""))
        document.add_paragraph()
    document.save(output_path)


def export_pdf(articles: list[dict[str, Any]], output_path: Path) -> None:
    reportlab = require_module("reportlab", "reportlab")
    pagesizes = __import__("reportlab.lib.pagesizes", fromlist=["A4"])
    styles_mod = __import__("reportlab.lib.styles", fromlist=["getSampleStyleSheet"])
    fonts_mod = __import__("reportlab.pdfbase.cidfonts", fromlist=["UnicodeCIDFont"])
    pdfmetrics = __import__("reportlab.pdfbase.pdfmetrics", fromlist=["registerFont"])
    platypus = __import__("reportlab.platypus", fromlist=["SimpleDocTemplate", "Paragraph", "Spacer"])

    pdfmetrics.registerFont(fonts_mod.UnicodeCIDFont("STSong-Light"))
    doc = platypus.SimpleDocTemplate(str(output_path), pagesize=pagesizes.A4)
    styles = styles_mod.getSampleStyleSheet()
    for style_name in ["Title", "Heading2", "BodyText"]:
        styles[style_name].fontName = "STSong-Light"
    story = [platypus.Paragraph("文献阅读整理表", styles["Title"]), platypus.Spacer(1, 12)]
    for article in articles:
        heading = html.escape(f"{article.get('id', '')} {article.get('title', '未命名文献')}".strip())
        story.append(platypus.Paragraph(heading, styles["Heading2"]))
        for key, label in FIELDS[1:]:
            text = html.escape(normalize_value(article.get(key, ""))).replace("\n", "<br/>")
            story.append(platypus.Paragraph(f"<b>{label}</b>: {text}", styles["BodyText"]))
            story.append(platypus.Spacer(1, 6))
        story.append(platypus.Spacer(1, 12))
    doc.build(story)


def parse_args(argv: Iterable[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Export literature notes JSON.")
    parser.add_argument("json_path", type=Path)
    parser.add_argument("--out-dir", type=Path, default=Path("."))
    parser.add_argument("--basename", default="literature_notes")
    parser.add_argument("--formats", nargs="+", choices=["xlsx", "docx", "pdf"], default=["xlsx", "docx", "pdf"])
    return parser.parse_args(argv)


def main(argv: Iterable[str] | None = None) -> int:
    args = parse_args(argv or sys.argv[1:])
    articles = load_articles(args.json_path)
    args.out_dir.mkdir(parents=True, exist_ok=True)

    exporters = {
        "xlsx": export_xlsx,
        "docx": export_docx,
        "pdf": export_pdf,
    }
    for fmt in args.formats:
        output_path = args.out_dir / f"{args.basename}.{fmt}"
        exporters[fmt](articles, output_path)
        print(output_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
