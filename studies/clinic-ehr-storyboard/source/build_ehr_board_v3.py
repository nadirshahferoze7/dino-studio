from pathlib import Path
from sys import argv

import fitz
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import Paragraph

font_dir = Path("/usr/share/fonts/truetype/liberation")
pdfmetrics.registerFont(TTFont("Storyboard", font_dir / "LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Storyboard-Bold", font_dir / "LiberationSans-Bold.ttf"))
pdfmetrics.registerFontFamily("Storyboard", normal="Storyboard", bold="Storyboard-Bold")

original_art = ImageReader(argv[1])
revised_art = ImageReader(argv[2])
target = Path("Dino_EHR_Storyboard_v3.pdf").resolve()
pdf = Canvas(str(target), pagesize=(480, 600))
pdf.setTitle("Why Am I Giving My Details Again?")
ink = HexColor("#15372f")
muted = HexColor("#446052")
cream = HexColor("#faf3e5")
gold = HexColor("#a56819")
cards = [
    ("Before · Paper records", "Dino checks in",
     ["Bird finds Dino’s paper file using his medical record (MR) number.",
      "<b>Bird</b>  “Your address?” &nbsp; <b>Dino</b>  “12 Fern Lane.”"],
     "You’re the clinic’s improvement lead. Watch both desks."),
    ("Before · The next desk", "Why Am I Giving<br/>My Details Again?",
     ["Nurse opens a separate paper form.",
      "<b>Nurse</b>  “Your address?”",
      "<b>Dino</b>  “Why am I giving my details again? I just gave them at reception.”"],
     None),
    ("Your decision", "What would you change?",
     ["Look at the two forms. Which step adds work without helping the team check who Dino is?"],
     "Decide before you swipe."),
    ("Proposed change · EHR trial", "One shared record",
     ["You suggest a shared electronic health record (EHR). Bird enters the address once.",
      "<b>Nurse</b>  “I’ll find your record by MR number, confirm your identity and check your saved address.”"],
     "Who runs the trial? What will you measure?"),
    ("Your trial", "Test it at both desks",
     ["<b>Bird</b>  “I’ll organise Tuesday morning’s trial.”",
      "<b>Nurse</b>  “I’ll compare time per patient and address errors with Monday’s paper process.”"],
     None),
    ("What you applied", "Three parts of the change",
     ["<b>Lean</b> helped you spot duplicate work.",
      "<b>EHR</b> lets both desks use the same record.",
      "<b>Project management</b> gave the trial an owner, a date and measures to compare."],
     None),
]

def paragraph(copy, x, y, width, size=18, color=ink, bold=False):
    style = ParagraphStyle("copy", fontName="Storyboard-Bold" if bold else "Storyboard",
                           fontSize=size, leading=size * 1.17, textColor=color)
    block = Paragraph(copy, style)
    _, height = block.wrap(width, 600)
    block.drawOn(pdf, x, y - height)
    return y - height

def scene(art, cell, x, y, width, height):
    left, top, right, bottom = cell
    pdf.saveState()
    window = pdf.beginPath()
    window.roundRect(x, y, width, height, 12)
    pdf.clipPath(window, stroke=0)
    full_width = width / (right - left)
    full_height = height / (bottom - top)
    pdf.drawImage(art, x - left * full_width, y - (1 - bottom) * full_height,
                  width=full_width, height=full_height)
    pdf.restoreState()

cells = []
for row in range(3):
    for col in range(2):
        cells.append((col/2+.006, row/3+.006, (col+1)/2-.006, (row+1)/3-.006))

for i, (label, title, lines, prompt) in enumerate(cards):
    pdf.setFillColor(cream)
    pdf.rect(0, 0, 480, 600, fill=1, stroke=0)
    paragraph(label.upper(), 26, 572, 428, 12, gold, True)
    paragraph(title, 26, 549, 428, 31, ink, True)
    art = original_art if i in (2, 4) else revised_art
    scene(art, cells[i], 26, 198, 428, 270)
    if i == 2:
        pdf.setFillColor(ink)
        pdf.setFont('Storyboard-Bold', 9)
        for center in (154, 337):
            pdf.drawCentredString(center, 330, '12 Fern Lane')
    y = 184
    for line in lines:
        y = paragraph(line, 26, y, 428) - 7
    if prompt:
        y = paragraph(prompt, 26, y-5, 428, 15, muted, True)
    assert y > 44, (i, y)
    pdf.setStrokeColor(HexColor("#c9c5af"))
    pdf.line(26, 43, 454, 43)
    paragraph("ILLUSTRATED SCENARIO · REDUCING DUPLICATE WORK", 26, 30, 350, 10, muted, True)
    pdf.setFillColor(muted)
    pdf.setFont("Storyboard-Bold", 10)
    pdf.drawRightString(454, 21, f"{i+1} / 6")
    pdf.showPage()

pdf.save()
doc = fitz.open(target)
assert len(doc) == 6
for i, page in enumerate(doc, 1):
    visible = page.get_text()
    assert f"{i} / 6" in visible
    assert "ILLUSTRATED SCENARIO · REDUCING DUPLICATE WORK" in visible
    if i == 1:
        assert "Dino checks in" in visible
    if i == 2:
        assert "Why Am I Giving\nMy Details Again?" in visible
    page.get_pixmap(matrix=fitz.Matrix(.65,.65), alpha=False).save(f"ehr-v3-review-{i}.png")
print(target)
