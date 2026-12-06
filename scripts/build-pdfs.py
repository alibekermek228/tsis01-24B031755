"""Build the two required PDF deliverables from the repository's Markdown and CSV sources."""

from __future__ import annotations

import csv
import html
import re
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "submission"
FONT_DIR = Path("C:/Windows/Fonts")
pdfmetrics.registerFont(TTFont("Arial", str(FONT_DIR / "arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", str(FONT_DIR / "arialbd.ttf")))
pdfmetrics.registerFontFamily("Arial", normal="Arial", bold="Arial-Bold")

STYLES = getSampleStyleSheet()
STYLES.add(ParagraphStyle(name="CoverTitleLocal", fontName="Arial-Bold", fontSize=24, leading=29, textColor=colors.HexColor("#111111"), spaceAfter=9 * mm))
STYLES.add(ParagraphStyle(name="SubtitleLocal", fontName="Arial", fontSize=11, leading=16, textColor=colors.HexColor("#444444"), spaceAfter=5 * mm))
STYLES.add(ParagraphStyle(name="H1Local", fontName="Arial-Bold", fontSize=15, leading=20, textColor=colors.HexColor("#111111"), spaceBefore=8 * mm, spaceAfter=3 * mm, keepWithNext=True))
STYLES.add(ParagraphStyle(name="H2Local", fontName="Arial-Bold", fontSize=10.5, leading=15, textColor=colors.HexColor("#222222"), spaceBefore=5 * mm, spaceAfter=2 * mm, keepWithNext=True))
STYLES.add(ParagraphStyle(name="BodyLocal", fontName="Arial", fontSize=9, leading=13.4, spaceAfter=2.3 * mm, alignment=TA_LEFT))
STYLES.add(ParagraphStyle(name="SmallLocal", fontName="Arial", fontSize=7.6, leading=10.2, spaceAfter=1.5 * mm))
STYLES.add(ParagraphStyle(name="CellLocal", fontName="Arial", fontSize=7.3, leading=10))
STYLES.add(ParagraphStyle(name="CellHeadLocal", fontName="Arial-Bold", fontSize=7.3, leading=10, textColor=colors.white))


def paragraph(text: str, style: str = "BodyLocal") -> Paragraph:
    value = html.escape(text.strip())
    value = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", value)
    value = re.sub(r"`([^`]+)`", r"<font color='#333333'>\1</font>", value)
    return Paragraph(value, STYLES[style])


def page_frame(canvas, doc):
    canvas.saveState()
    width, height = A4
    canvas.setStrokeColor(colors.HexColor("#999999"))
    canvas.line(19 * mm, height - 19 * mm, width - 19 * mm, height - 19 * mm)
    canvas.setFont("Arial", 7.5)
    canvas.setFillColor(colors.HexColor("#666666"))
    canvas.drawString(19 * mm, 13 * mm, "Yermekuly Alibek  |  24B031755  |  TSIS 01")
    canvas.drawRightString(width - 19 * mm, 13 * mm, str(doc.page))
    canvas.restoreState()


def make_doc(path: Path, story: list):
    doc = BaseDocTemplate(str(path), pagesize=A4, leftMargin=19 * mm, rightMargin=19 * mm, topMargin=26 * mm, bottomMargin=23 * mm, title=path.stem, author="Yermekuly Alibek")
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates(PageTemplate(id="body", frames=[frame], onPage=page_frame))
    doc.build(story)


def md_blocks(path: Path, max_heading_level=2):
    lines = path.read_text(encoding="utf-8").splitlines()
    blocks = []
    buf = []
    table_lines = []

    if lines and lines[0].strip() == "---":
        end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
        if end is not None:
            fields = dict(line.split(":", 1) for line in lines[1:end] if ":" in line)
            if path.name.startswith("exchange-"):
                blocks.append(paragraph(f"Exchange {fields.get('id', '').strip()} - {fields.get('stage', '').strip()}", "H1Local"))
            lines = lines[end + 1 :]

    def flush():
        if buf:
            blocks.append(paragraph(" ".join(buf)))
            buf.clear()

    def flush_table():
        if not table_lines:
            return
        parsed = []
        for row in table_lines:
            cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells):
                continue
            parsed.append(cells)
        table_lines.clear()
        if not parsed:
            return
        count = len(parsed[0])
        if count == 5:
            widths = [15, 48, 24, 43, 42]
        elif count == 4:
            widths = [35, 45, 35, 57]
        else:
            widths = [172 / count] * count
        data = [[paragraph(cell, "CellHeadLocal" if index == 0 else "CellLocal") for cell in row] for index, row in enumerate(parsed)]
        table = Table(data, colWidths=[w * mm for w in widths], repeatRows=1, hAlign="LEFT")
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#222222")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 4),
            ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("LINEBELOW", (0, 1), (-1, -1), 0.25, colors.HexColor("#CCCCCC")),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F7F7F7")]),
        ]))
        blocks.append(table)

    for raw in lines:
        line = raw.strip()
        if not line:
            flush()
            flush_table()
            continue
        if line.startswith("|"):
            flush()
            table_lines.append(line)
            continue
        flush_table()
        if line.startswith("# "):
            flush()
            blocks.append(paragraph(line[2:], "H1Local"))
        elif line.startswith("## ") and max_heading_level >= 2:
            flush()
            blocks.append(paragraph(line[3:], "H2Local"))
        elif line.startswith("- ") or re.match(r"^\d+\. ", line):
            flush()
            blocks.append(paragraph("- " + re.sub(r"^\d+\. ", "", line.removeprefix("- ")), "BodyLocal"))
        elif line.startswith("```"):
            flush()
        else:
            buf.append(line)
    flush()
    flush_table()
    return blocks


def csv_table(path: Path, columns: list[tuple[str, str, float]], limit: int | None = None):
    rows = list(csv.DictReader(path.open(encoding="utf-8-sig", newline="")))
    if limit is not None:
        rows = rows[:limit]
    data = [[paragraph(label, "CellHeadLocal") for _, label, _ in columns]]
    for row in rows:
        data.append([paragraph(row.get(key, ""), "CellLocal") for key, _, _ in columns])
    table = Table(data, colWidths=[w * mm for _, _, w in columns], repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#222222")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LINEBELOW", (0, 0), (-1, 0), 0.5, colors.HexColor("#222222")),
        ("LINEBELOW", (0, 1), (-1, -1), 0.25, colors.HexColor("#CCCCCC")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F7F7F7")]),
    ]))
    return table


def build_report():
    story = [
        Spacer(1, 16 * mm),
        paragraph("TSIS 01 | Personal portfolio", "CoverTitleLocal"),
        paragraph("Yermekuly Alibek  |  24B031755  |  Tue, 16 - 19", "SubtitleLocal"),
        paragraph("Information Systems, KBTU. Public source: https://github.com/alibekermek228/tsis01-24B031755", "SubtitleLocal"),
        paragraph("This report follows the working Markdown and CSV files in the repository. Unverified work is marked as pending.", "BodyLocal"),
        PageBreak(),
    ]
    for name in ["01_requirements.md", "02_content_privacy.md", "03_design.md"]:
        story.extend(md_blocks(ROOT / "docs" / name))
    story.append(paragraph("Requirements register", "H1Local"))
    story.append(csv_table(ROOT / "docs/requirements.csv", [("id", "ID", 20), ("type", "Type", 17), ("text", "Requirement or acceptance criterion", 115), ("iteration", "Iter.", 20)]))
    story.extend(md_blocks(ROOT / "docs/04_testing.md"))
    story.append(paragraph("Test results", "H1Local"))
    story.append(csv_table(ROOT / "docs/tests.csv", [("test_id", "Test", 19), ("ac_id", "AC", 19), ("actual", "Observed result", 109), ("result", "Result", 25)]))
    story.extend(md_blocks(ROOT / "docs/05_ai_review.md"))
    story.extend(md_blocks(ROOT / "docs/06_deployment.md"))
    story.extend(md_blocks(ROOT / "docs/08_checkpoints.md"))
    story.append(PageBreak())
    story.extend(md_blocks(ROOT / "docs/07_reflection.md"))
    story.append(paragraph("Sources", "H1Local"))
    story.append(paragraph("Course assignment: Lesson 14 - Software Engineering - TSIS 01.pdf. Format: TSIS #01 Submission Guide 1.pdf. Working evidence: public repository files and linked source projects.", "BodyLocal"))
    make_doc(OUT / "01_Report.pdf", story)


def build_ai_evidence():
    story = [
        Spacer(1, 12 * mm),
        paragraph("TSIS 01 | AI evidence", "CoverTitleLocal"),
        paragraph("Yermekuly Alibek  |  24B031755", "SubtitleLocal"),
        paragraph("The records below transcribe real messages in the current Codex chat. Each file states what was used and how it was verified. Repeated ongoing task prompts are identified as such; no independent AI session is invented.", "BodyLocal"),
        PageBreak(),
    ]
    for path in sorted((ROOT / "ai").glob("exchange-*.md")):
        story.extend(md_blocks(path))
        story.append(Spacer(1, 4 * mm))
    story.append(paragraph("First usable output", "H1Local"))
    story.extend(md_blocks(ROOT / "docs/evidence/first-output.md"))
    story.append(PageBreak())
    story.append(paragraph("Review decisions", "H1Local"))
    story.extend(md_blocks(ROOT / "docs/05_ai_review.md"))
    make_doc(OUT / "03_AI_Evidence.pdf", story)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build_report()
    build_ai_evidence()
    print(OUT / "01_Report.pdf")
    print(OUT / "03_AI_Evidence.pdf")
