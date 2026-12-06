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
from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String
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


def box(drawing: Drawing, x: float, y: float, width: float, height: float, label: str):
    drawing.add(Rect(x, y, width, height, strokeColor=colors.HexColor("#333333"), fillColor=colors.white, strokeWidth=0.9))
    drawing.add(String(x + width / 2, y + height / 2 - 3, label, fontName="Arial", fontSize=8.3, textAnchor="middle"))


def arrow(drawing: Drawing, x1: float, y1: float, x2: float, y2: float):
    drawing.add(Line(x1, y1, x2, y2, strokeColor=colors.HexColor("#444444"), strokeWidth=0.8))
    if abs(x2 - x1) > abs(y2 - y1):
        sign = 1 if x2 > x1 else -1
        drawing.add(Polygon([x2, y2, x2 - sign * 5, y2 + 2.5, x2 - sign * 5, y2 - 2.5], fillColor=colors.HexColor("#444444"), strokeColor=None))
    else:
        sign = 1 if y2 > y1 else -1
        drawing.add(Polygon([x2, y2, x2 - 2.5, y2 - sign * 5, x2 + 2.5, y2 - sign * 5], fillColor=colors.HexColor("#444444"), strokeColor=None))


def component_diagram():
    drawing = Drawing(480, 190)
    box(drawing, 5, 135, 98, 34, "InfinityFree HTTPS")
    box(drawing, 143, 135, 100, 34, "index.html")
    box(drawing, 285, 135, 90, 34, "style.css")
    box(drawing, 143, 72, 100, 34, "app.js")
    box(drawing, 285, 72, 90, 34, "content.js")
    box(drawing, 390, 72, 86, 34, "localStorage")
    box(drawing, 285, 8, 90, 34, "Mail client")
    arrow(drawing, 103, 152, 143, 152)
    arrow(drawing, 243, 152, 285, 152)
    arrow(drawing, 193, 135, 193, 106)
    arrow(drawing, 243, 89, 285, 89)
    arrow(drawing, 375, 89, 390, 89)
    arrow(drawing, 193, 72, 193, 25)
    arrow(drawing, 193, 25, 285, 25)
    return drawing


def sequence_diagram():
    drawing = Drawing(480, 208)
    actors = [(44, "Visitor"), (138, "Buttons"), (232, "app.js"), (326, "content.js"), (426, "Storage")]
    for x, name in actors:
        box(drawing, x - 37, 171, 74, 27, name)
        drawing.add(Line(x, 170, x, 18, strokeColor=colors.HexColor("#AAAAAA"), strokeWidth=0.5, strokeDashArray=[3, 3]))
    steps = [
        (44, 138, 146, "select language"),
        (138, 232, 121, "language code"),
        (232, 326, 96, "read strings"),
        (326, 232, 71, "translations"),
        (232, 426, 46, "save code"),
        (232, 44, 21, "update page and lang"),
    ]
    for x1, x2, y, label in steps:
        arrow(drawing, x1, y, x2, y)
        drawing.add(String((x1 + x2) / 2, y + 5, label, fontName="Arial", fontSize=7.5, textAnchor="middle"))
    return drawing


def wireframe_diagram():
    drawing = Drawing(480, 166)
    drawing.add(String(10, 151, "Desktop 1440 px", fontName="Arial-Bold", fontSize=9))
    drawing.add(String(309, 151, "Mobile 375 px", fontName="Arial-Bold", fontSize=9))
    drawing.add(Rect(10, 8, 270, 132, strokeColor=colors.HexColor("#333333"), fillColor=colors.white, strokeWidth=0.8))
    drawing.add(Rect(309, 8, 135, 132, strokeColor=colors.HexColor("#333333"), fillColor=colors.white, strokeWidth=0.8))
    for x, y, w, h, label in [
        (16, 112, 258, 21, "Logo    Navigation    KK / RU / EN"),
        (16, 65, 258, 40, "Intro / portrait / work link"),
        (16, 36, 125, 22, "Education / subjects"),
        (149, 36, 125, 22, "Projects / plans"),
        (16, 14, 258, 16, "Contact / privacy"),
        (315, 112, 123, 21, "Logo   Languages   Menu"),
        (315, 81, 123, 25, "Intro / portrait"),
        (315, 57, 123, 18, "Education / subjects"),
        (315, 35, 123, 18, "Activities / projects"),
        (315, 14, 123, 16, "Plans / contact / privacy"),
    ]:
        drawing.add(Rect(x, y, w, h, strokeColor=colors.HexColor("#999999"), fillColor=None, strokeWidth=0.5))
        drawing.add(String(x + w / 2, y + h / 2 - 2.5, label, fontName="Arial", fontSize=6.6, textAnchor="middle"))
    return drawing


def site_map_diagram():
    drawing = Drawing(480, 180)
    box(drawing, 12, 138, 115, 30, "KK / RU / EN")
    box(drawing, 182, 138, 115, 30, "Home / Intro")
    arrow(drawing, 127, 153, 182, 153)
    targets = [
        (10, 74, "Education"), (130, 74, "Subjects"), (250, 74, "Activities"), (370, 74, "Projects"),
        (70, 10, "Plans"), (190, 10, "Contact"), (310, 10, "Privacy"),
    ]
    drawing.add(Line(239, 138, 239, 121, strokeColor=colors.HexColor("#444444"), strokeWidth=0.8))
    drawing.add(Line(65, 121, 425, 121, strokeColor=colors.HexColor("#444444"), strokeWidth=0.8))
    for x, y, label in targets:
        box(drawing, x, y, 100, 29, label)
        center = x + 50
        if y == 74:
            arrow(drawing, center, 121, center, y + 29)
        else:
            drawing.add(Line(center, 74, center, y + 29, strokeColor=colors.HexColor("#444444"), strokeWidth=0.8))
            arrow(drawing, center, y + 38, center, y + 29)
    return drawing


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
    story.append(PageBreak())
    story.append(paragraph("Design diagrams and wireframes", "H1Local"))
    story.append(paragraph("Component relationships", "H2Local"))
    story.append(component_diagram())
    story.append(paragraph("Editable source: docs/diagrams/components.mmd", "SmallLocal"))
    story.append(paragraph("Language-switch sequence", "H2Local"))
    story.append(sequence_diagram())
    story.append(paragraph("Editable source: docs/diagrams/language-sequence.mmd", "SmallLocal"))
    story.append(PageBreak())
    story.append(paragraph("Low-fidelity layout sketches", "H1Local"))
    story.append(wireframe_diagram())
    story.append(paragraph("Editable source: docs/diagrams/wireframes.md", "SmallLocal"))
    story.append(paragraph("Section map", "H2Local"))
    story.append(site_map_diagram())
    story.append(paragraph("Editable source: docs/diagrams/site-map.mmd", "SmallLocal"))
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
