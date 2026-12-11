"""Build the two PDF samples from their Markdown sources."""

from html import escape
from pathlib import Path
import re

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

NAVY = colors.HexColor("#152C45")
MUTED = colors.HexColor("#46566A")
LINE = colors.HexColor("#DAE4EB")
LIGHT = colors.HexColor("#F2F6FA")
TEAL = colors.HexColor("#16746C")
TEXT = ParagraphStyle("Body", fontName="Helvetica", fontSize=10.1, leading=15,
                      textColor=NAVY, spaceAfter=8, alignment=TA_LEFT)
TITLE = ParagraphStyle("Title", parent=TEXT, fontName="Helvetica-Bold", fontSize=25,
                       leading=30, spaceAfter=16, keepWithNext=True)
SECTION = ParagraphStyle("Section", parent=TEXT, fontName="Helvetica-Bold", fontSize=15,
                         leading=18, spaceBefore=11, spaceAfter=8, keepWithNext=True)
SUB = ParagraphStyle("Finding", parent=TEXT, fontName="Helvetica-Bold", fontSize=11.5,
                     leading=15, spaceBefore=7, textColor=TEAL, keepWithNext=True)
CELL = ParagraphStyle("Cell", parent=TEXT, fontSize=9, leading=12, spaceAfter=0)
CELL_HEAD = ParagraphStyle("Cell heading", parent=CELL, fontName="Helvetica-Bold", textColor=colors.white)


def rich(text):
    text = text.replace("—", "-").replace("–", "-").replace("’", "'")
    text = escape(text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 <font color='#46566A' size='8.5'>(\2)</font>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    return re.sub(r"`([^`]+)`", r"<font name='Courier' size='8.5'>\1</font>", text)


def table(rows):
    widths = [64, 140, 77, 227] if len(rows[0]) == 4 else [125, 137, 246]
    if len(rows[0]) == 2:
        widths = [125, 383]
    cells = [[Paragraph(rich(cell), CELL_HEAD if index == 0 else CELL) for cell in row]
             for index, row in enumerate(rows)]
    result = Table(cells, colWidths=widths, repeatRows=1, hAlign="LEFT")
    result.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("ROWBACKGROUNDS", (0, 1), (-1, -1), [LIGHT, colors.white]),
        ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return result


def flowables(markdown, page_break_before):
    rows = []
    for line in markdown.splitlines() + [""]:
        if line.startswith("|"):
            cells = [cell.strip() for cell in line.strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", cell) for cell in cells):
                rows.append(cells)
            continue
        if rows:
            yield table(rows)
            yield Spacer(1, 10)
            rows = []
        if line.startswith(page_break_before):
            yield PageBreak()
        for prefix, style in [("### ", SUB), ("## ", SECTION), ("# ", TITLE)]:
            if line.startswith(prefix):
                yield Paragraph(rich(line[len(prefix):]), style)
                break
        else:
            if line.startswith("- "):
                yield Paragraph(rich(line[2:]), TEXT, bulletText="•")
            elif line.strip():
                yield Paragraph(rich(line.strip()), TEXT)


def decorate(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(TEAL)
    canvas.setLineWidth(1.5)
    canvas.line(52, 748, 560, 748)
    canvas.setFont("Helvetica-Bold", 8.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(52, 758, "PETER OLAITAN  /  CONTROLLED LAB ASSESSMENT")
    canvas.setStrokeColor(LINE)
    canvas.line(52, 39, 560, 39)
    canvas.setFont("Helvetica", 8)
    canvas.drawString(52, 25, "Training sample  |  Synthetic evidence  |  AI-assisted")
    canvas.drawRightString(560, 25, f"Page {doc.page}")
    canvas.restoreState()


def build(root):
    destination = root / "pdf"
    destination.mkdir(exist_ok=True)
    for file in sorted((root / "reports").glob("*.md")):
        markdown = file.read_text(encoding="utf-8")
        document = SimpleDocTemplate(
            str(destination / f"{file.stem}.pdf"), pagesize=letter,
            leftMargin=52, rightMargin=52, topMargin=61, bottomMargin=51,
            title=markdown.splitlines()[0].lstrip("# "), author="Peter Olaitan portfolio",
            invariant=1,
        )
        break_before = "### WEB-01" if file.stem == "http-header-assessment" else "## Findings"
        document.build(list(flowables(markdown, break_before)), onFirstPage=decorate, onLaterPages=decorate)


if __name__ == "__main__":
    build(Path(__file__).resolve().parents[1])
