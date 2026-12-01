# DOCX and PDF generation guide

This guide describes a repeatable way to export an approved resume. Generate the DOCX first as the editable source, then create or export the PDF from the reviewed document.

## Recommended document design

- Use a single-column layout and standard headings.
- Use common fonts such as Arial, Calibri, or Aptos.
- Keep contact details in the document body rather than relying on headers, footers, icons, or text boxes.
- Use real paragraph styles for section headings.
- Use simple bullets and consistent date formatting.
- Avoid tables, columns, charts, skill bars, decorative icons, and images unless the user specifically needs them.
- Keep hyperlinks readable and ensure the displayed text identifies the destination.
- Do not shrink the font excessively to force a page count.

## Generate an editable DOCX

Install the dependency:

```bash
python -m pip install python-docx
```

Create the document with `python-docx`. Use a document template or build paragraphs with styles. Minimal example:

```python
from docx import Document
from docx.shared import Inches, Pt

doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.55)
section.bottom_margin = Inches(0.55)
section.left_margin = Inches(0.7)
section.right_margin = Inches(0.7)

normal = doc.styles["Normal"]
normal.font.name = "Arial"
normal.font.size = Pt(9.5)

doc.add_heading("Alex Morgan", level=0)
doc.add_paragraph("alex.morgan@example.com | +1 202-555-0148")
doc.add_heading("Professional Summary", level=1)
doc.add_paragraph("Evidence-based professional summary goes here.")
doc.add_heading("Experience", level=1)
doc.add_heading("Data Engineer | Example Analytics Ltd.", level=2)
doc.add_paragraph("January 2022 – Present")
doc.add_paragraph(
    "Developed and maintained data pipelines using verified technologies and scope.",
    style="List Bullet",
)
doc.save("resume.docx")
```

Replace the fictional content with candidate-approved facts. Use paragraphs and styles rather than positioning text in floating objects.

## Generate a PDF directly

For a text-first PDF generated from approved content, install ReportLab:

```bash
python -m pip install reportlab
```

Minimal Platypus example:

```python
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer

doc = SimpleDocTemplate(
    "resume.pdf",
    pagesize=A4,
    rightMargin=16 * mm,
    leftMargin=16 * mm,
    topMargin=14 * mm,
    bottomMargin=14 * mm,
)
styles = getSampleStyleSheet()
body = ParagraphStyle("ResumeBody", parent=styles["BodyText"], fontName="Helvetica", fontSize=9, leading=11)
story = [
    Paragraph("Alex Morgan", styles["Title"]),
    Paragraph("alex.morgan@example.com | +1 202-555-0148", body),
    Spacer(1, 8),
    Paragraph("Professional Summary", styles["Heading2"]),
    Paragraph("Candidate-approved professional summary goes here.", body),
]
doc.build(story)
```

Use ReportLab Platypus flowables for text layout. Escape special XML characters in candidate-provided strings before inserting them into Paragraph objects. For most users, exporting the reviewed DOCX to PDF using Microsoft Word or LibreOffice helps preserve the same layout.

## Validate before delivery

1. Reopen the DOCX and confirm that text, bullets, links, and page breaks are intact.
2. Extract text from the PDF and check reading order.
3. Confirm that email, phone, dates, headings, and hyperlinks are correct.
4. Check that no placeholder text remains.
5. Compare the DOCX and PDF content; they should contain the same approved claims.
6. Run the automated checker in `scripts/check_resume.py`.
7. Ask the candidate to review the final files before applying.

## Important limitations

DOCX/PDF generation is a formatting/export step, not factual verification. PDF extraction and automated checks can miss visual defects or incorrectly ordered columns. The checker is a heuristic quality gate, not an ATS simulator or guarantee.
