#!/usr/bin/env python3
"""Render PAPER.md to PDF with the figures embedded.

Uses reportlab.  The Markdown is handled by a deliberately small, explicit
subset renderer (headings, paragraphs, tables, images, lists, rules, inline
bold/italic/code) rather than a general converter, so the layout is
deterministic and reproducible from this package alone.
"""
from __future__ import annotations

import argparse
import pathlib
import re
import html

from reportlab.lib import colors
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, Image, KeepTogether,
                                ListFlowable, ListItem, PageBreak, PageTemplate,
                                Paragraph, Spacer, Table, TableStyle)

INK = colors.HexColor("#1a1a2e")
ACCENT = colors.HexColor("#2471a3")
RULE = colors.HexColor("#bdc3c7")
BANNER = colors.HexColor("#1a1a2e")


def styles():
    sheet = getSampleStyleSheet()
    out = {
        "title": ParagraphStyle("title", parent=sheet["Title"], fontSize=19,
                                leading=23, textColor=INK, spaceAfter=4),
        "subtitle": ParagraphStyle("subtitle", parent=sheet["Normal"], fontSize=10.5,
                                   leading=14, textColor=colors.HexColor("#34495e"),
                                   alignment=TA_CENTER, spaceAfter=10),
        "h1": ParagraphStyle("h1", parent=sheet["Heading1"], fontSize=13.5,
                             leading=17, textColor=INK, spaceBefore=13, spaceAfter=5),
        "h2": ParagraphStyle("h2", parent=sheet["Heading2"], fontSize=11,
                             leading=14, textColor=ACCENT, spaceBefore=9, spaceAfter=3),
        "h3": ParagraphStyle("h3", parent=sheet["Heading3"], fontSize=10,
                             leading=13, textColor=INK, spaceBefore=7, spaceAfter=2),
        "body": ParagraphStyle("body", parent=sheet["Normal"], fontSize=9.1,
                               leading=12.6, alignment=TA_JUSTIFY, textColor=INK,
                               spaceAfter=5),
        "bullet": ParagraphStyle("bullet", parent=sheet["Normal"], fontSize=9.1,
                                 leading=12.4, textColor=INK),
        "caption": ParagraphStyle("caption", parent=sheet["Normal"], fontSize=7.8,
                                  leading=10, textColor=colors.HexColor("#566573"),
                                  alignment=TA_CENTER, spaceBefore=2, spaceAfter=8),
        "cell": ParagraphStyle("cell", parent=sheet["Normal"], fontSize=7.3,
                               leading=9.2, textColor=INK),
        "cellhead": ParagraphStyle("cellhead", parent=sheet["Normal"], fontSize=7.3,
                                   leading=9.2, textColor=colors.white),
        "code": ParagraphStyle("code", parent=sheet["Code"], fontSize=7.6,
                               leading=9.8, textColor=INK,
                               backColor=colors.HexColor("#f4f6f7"),
                               leftIndent=6, rightIndent=6, spaceBefore=3, spaceAfter=5),
        "quote": ParagraphStyle("quote", parent=sheet["Normal"], fontSize=9.4,
                                leading=12.6, textColor=INK, leftIndent=14,
                                rightIndent=10, spaceBefore=3, spaceAfter=6,
                                borderColor=ACCENT, borderWidth=0,
                                backColor=colors.HexColor("#eaf2f8")),
    }
    return out


_INLINE = [
    (re.compile(r"`([^`]+)`"), r'<font face="Courier" size="8">\1</font>'),
    (re.compile(r"\*\*([^*]+)\*\*"), r"<b>\1</b>"),
    (re.compile(r"(?<![*\w])\*([^*]+)\*(?![*\w])"), r"<i>\1</i>"),
    (re.compile(r"<sub>([^<]+)</sub>"), r"<sub>\1</sub>"),
    (re.compile(r"<sup>([^<]+)</sup>"), r"<sup>\1</sup>"),
]


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = text.replace("&lt;sub&gt;", "<sub>").replace("&lt;/sub&gt;", "</sub>")
    text = text.replace("&lt;sup&gt;", "<sup>").replace("&lt;/sup&gt;", "</sup>")
    text = text.replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")
    for pattern, replacement in _INLINE:
        text = pattern.sub(replacement, text)
    text = (text.replace("×", "×").replace("−", "−").replace("₂", "<sub>2</sub>")
                .replace("⁻¹", "<sup>-1</sup>").replace("²", "<sup>2</sup>"))
    return text


def split_row(line: str):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def build(md_path: pathlib.Path, out_path: pathlib.Path, figdir: pathlib.Path):
    st = styles()
    lines = md_path.read_text(encoding="utf-8").splitlines()
    story = []
    i = 0
    title_done = False
    subtitle_done = False
    subtitle_lines = []

    while i < len(lines):
        line = lines[i]

        if not line.strip():
            i += 1
            continue

        if line.startswith("---") and set(line.strip()) == {"-"}:
            story.append(Spacer(1, 5))
            i += 1
            continue

        if line.startswith("# ") and not title_done:
            story.append(Paragraph(inline(line[2:]), st["title"]))
            title_done = True
            i += 1
            continue

        # Exactly one '## ' line directly under the title is the deck; every
        # later '## ' is a section heading.
        if line.startswith("## ") and title_done and not subtitle_done:
            subtitle_lines.append(line[3:])
            subtitle_done = True
            i += 1
            continue

        if line.startswith("## "):
            story.append(Paragraph(inline(line[3:]), st["h1"]))
            i += 1
            continue

        if line.startswith("### "):
            story.append(Paragraph(inline(line[4:]), st["h2"]))
            i += 1
            continue

        if line.startswith("#### "):
            story.append(Paragraph(inline(line[5:]), st["h3"]))
            i += 1
            continue

        if line.startswith("```"):
            block = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                block.append(lines[i])
                i += 1
            i += 1
            text = "<br/>".join(html.escape(b) for b in block)
            story.append(Paragraph(text, st["code"]))
            continue

        if line.startswith("!["):
            match = re.match(r"!\[([^\]]*)\]\(([^)]+)\)", line)
            if match:
                caption, target = match.group(1), match.group(2)
                name = pathlib.Path(target).name
                path = figdir / name
                if path.exists():
                    img = Image(str(path))
                    maxw = 168 * mm
                    scale = min(1.0, maxw / img.imageWidth)
                    img.drawWidth = img.imageWidth * scale * 0.62
                    img.drawHeight = img.imageHeight * scale * 0.62
                    img.hAlign = "CENTER"
                    story.append(Spacer(1, 4))
                    story.append(img)
                    story.append(Paragraph(inline(caption), st["caption"]))
            i += 1
            continue

        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = split_row(lines[i])
                if not all(set(c) <= set("-: ") for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                width = max(len(r) for r in rows)
                data = []
                for ridx, row in enumerate(rows):
                    row = row + [""] * (width - len(row))
                    style = st["cellhead"] if ridx == 0 else st["cell"]
                    data.append([Paragraph(inline(c), style) for c in row])
                avail = 168 * mm
                table = Table(data, repeatRows=1, hAlign="LEFT",
                              colWidths=[avail / width] * width)
                table.setStyle(TableStyle([
                    ("BACKGROUND", (0, 0), (-1, 0), BANNER),
                    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                    ("GRID", (0, 0), (-1, -1), 0.4, RULE),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("TOPPADDING", (0, 0), (-1, -1), 2.4),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4),
                    ("LEFTPADDING", (0, 0), (-1, -1), 3.2),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 3.2),
                    ("ROWBACKGROUNDS", (0, 1), (-1, -1),
                     [colors.white, colors.HexColor("#f8f9f9")]),
                ]))
                story.append(Spacer(1, 3))
                story.append(table)
                story.append(Spacer(1, 6))
            continue

        if line.startswith("> "):
            block = []
            while i < len(lines) and lines[i].startswith("> "):
                block.append(lines[i][2:])
                i += 1
            story.append(Paragraph(inline(" ".join(block)), st["quote"]))
            continue

        if line.startswith("- ") or re.match(r"^\d+\. ", line):
            items = []
            ordered = bool(re.match(r"^\d+\. ", line))
            while i < len(lines) and (lines[i].startswith("- ")
                                      or re.match(r"^\d+\. ", lines[i])):
                text = re.sub(r"^(- |\d+\. )", "", lines[i])
                items.append(ListItem(Paragraph(inline(text), st["bullet"]),
                                      leftIndent=12))
                i += 1
            story.append(ListFlowable(items, bulletType="1" if ordered else "bullet",
                                      start="1", leftIndent=12))
            story.append(Spacer(1, 4))
            continue

        para = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(
                ("#", "|", ">", "```", "- ", "![")) \
                and not re.match(r"^\d+\. ", lines[i]):
            para.append(lines[i])
            i += 1
        if para:
            story.append(Paragraph(inline(" ".join(para)), st["body"]))

    if subtitle_lines:
        story.insert(1, Paragraph(inline(" ".join(subtitle_lines)),
                                  st["subtitle"]))

    def decorate(canvas, doc):
        canvas.saveState()
        canvas.setFont("Helvetica", 7.2)
        canvas.setFillColor(colors.HexColor("#7f8c8d"))
        canvas.drawString(21 * mm, 12 * mm,
                          "Does Reversibility Cool a Computer? — GLM Landauer thermal study, 29 December 2026")
        canvas.drawRightString(189 * mm, 12 * mm, f"page {doc.page}")
        canvas.setStrokeColor(RULE)
        canvas.setLineWidth(0.4)
        canvas.line(21 * mm, 15 * mm, 189 * mm, 15 * mm)
        canvas.restoreState()

    doc = BaseDocTemplate(str(out_path), pagesize=A4,
                          leftMargin=21 * mm, rightMargin=21 * mm,
                          topMargin=17 * mm, bottomMargin=19 * mm,
                          title="Does Reversibility Cool a Computer? — a GLM Landauer thermal study",
                          author="GLM Landauer thermal study",
                          subject="Landauer's principle, reversible computing, optimal read/write/delete procedure")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height,
                  id="body")
    doc.addPageTemplates([PageTemplate(id="main", frames=[frame],
                                       onPage=decorate)])
    doc.build(story)
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paper", default="paper/PAPER.md")
    parser.add_argument("--out", default="paper/PAPER.pdf")
    parser.add_argument("--figures", default="figures")
    args = parser.parse_args()
    paper = pathlib.Path(args.paper)
    out = pathlib.Path(args.out)
    figdir = pathlib.Path(args.figures)
    build(paper, out, figdir)
    print("wrote", out, out.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
