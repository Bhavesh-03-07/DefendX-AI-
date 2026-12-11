import os
import sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#555555"))
        
        # Header (Only from page 2 onwards)
        if self._pageNumber > 1:
            self.drawString(54, 11 * inch - 36, "Major Project Technical Report: Adversarial Attacks on Intrusion Detection Systems")
            self.setStrokeColor(colors.HexColor("#CCCCCC"))
            self.setLineWidth(0.5)
            self.line(54, 11 * inch - 42, 8.5 * inch - 54, 11 * inch - 42)
        
        # Footer
        page_text = f"Page {self._pageNumber} of {page_count}"
        self.drawRightString(8.5 * inch - 54, 36, page_text)
        self.drawString(54, 36, "Adversarial ML on NIDS — Complete Technical & Implementation Documentation")
        self.setStrokeColor(colors.HexColor("#CCCCCC"))
        self.setLineWidth(0.5)
        self.line(54, 46, 8.5 * inch - 54, 46)
        
        self.restoreState()

def build_full_report_pdf(filename="Adversarial_Attack_on_IDS_Full_Technical_Report.pdf"):
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=54
    )

    styles = getSampleStyleSheet()

    primary_color = colors.HexColor("#0F2942")   # Deep Dark Navy
    secondary_color = colors.HexColor("#1E5F74") # Teal Blue
    dark_neutral = colors.HexColor("#2D3748")    # Charcoal body
    accent_bg = colors.HexColor("#F0F4F8")
    border_color = colors.HexColor("#CBD5E0")

    title_style = ParagraphStyle(
        'RepTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=26,
        textColor=primary_color,
        alignment=1,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        'RepSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=12,
        leading=16,
        textColor=secondary_color,
        alignment=1,
        spaceAfter=15
    )

    h1_style = ParagraphStyle(
        'RepH1',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=primary_color,
        spaceBefore=14,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'RepH2',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=10.5,
        leading=14,
        textColor=secondary_color,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    h3_style = ParagraphStyle(
        'RepH3',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12,
        textColor=dark_neutral,
        spaceBefore=6,
        spaceAfter=2,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'RepBody',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=dark_neutral,
        spaceBefore=2,
        spaceAfter=5
    )

    bullet_style = ParagraphStyle(
        'RepBullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12,
        textColor=dark_neutral,
        leftIndent=15,
        spaceBefore=1,
        spaceAfter=2
    )

    code_block_style = ParagraphStyle(
        'RepCode',
        parent=styles['Normal'],
        fontName='Courier',
        fontSize=7.5,
        leading=9.5,
        textColor=colors.HexColor("#1A202C")
    )

    story = []

    # Title Page
    story.append(Spacer(1, 20))
    story.append(Paragraph("ADVERSARIAL ATTACKS ON INTRUSION DETECTION SYSTEMS", title_style))
    story.append(Paragraph("Evasion Dynamics, Constrained Universal Perturbations, and Defense Mechanisms", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=2, color=primary_color, spaceBefore=5, spaceAfter=15))

    meta_table_data = [
        [Paragraph("<b>Project Domain:</b>", body_style), Paragraph("Cybersecurity, Adversarial Machine Learning, Deep Reinforcement Learning", body_style)],
        [Paragraph("<b>Benchmark Dataset:</b>", body_style), Paragraph("CICIDS2017 Flow Benchmark (78 Feature Vectors)", body_style)],
        [Paragraph("<b>Target IDS Models:</b>", body_style), Paragraph("Deep Q-Network (DQN), 1D-CNN, MLP, RNN, Gradient Boosted Trees (GBT)", body_style)],
        [Paragraph("<b>Adversarial Attacks:</b>", body_style), Paragraph("Universal Adversarial Perturbations (UAP), FGSM, BIM, PGD, Gen-AAL, DFAL", body_style)],
        [Paragraph("<b>Defense & Serving:</b>", body_style), Paragraph("Feature Squeezing, PSI Drift Monitoring, FastAPI REST Service, Web Dashboards", body_style)],
    ]
    t_meta = Table(meta_table_data, colWidths=[130, 374])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), accent_bg),
        ('BOX', (0, 0), (-1, -1), 1, border_color),
        ('GRID', (0, 0), (-1, -1), 0.5, border_color),
        ('PADDING', (0, 0), (-1, -1), 5),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 15))

    # Read and parse technical chapters
    with open("TECHNICAL_REPORT_CHAPTER_STRUCTURE.md", "r", encoding="utf-8") as f:
        lines = f.readlines()

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue
        
        # Skip title and markdown dividers
        if stripped.startswith("# Adversarial Attack on Intrusion Detection") or stripped == "---":
            continue
        
        if stripped.startswith("# Chapter"):
            story.append(HRFlowable(width="100%", thickness=1, color=secondary_color, spaceBefore=10, spaceAfter=6))
            story.append(Paragraph(stripped.replace("# ", ""), h1_style))
        elif stripped.startswith("## "):
            story.append(Paragraph(stripped.replace("## ", ""), h2_style))
        elif stripped.startswith("### "):
            story.append(Paragraph(stripped.replace("### ", ""), h3_style))
        elif stripped.startswith("- "):
            story.append(Paragraph("• " + stripped[2:], bullet_style))
        elif stripped.startswith("**") and stripped.endswith("**"):
            story.append(Paragraph(stripped, h3_style))
        elif stripped.startswith("```"):
            continue
        else:
            # Regular text
            # Escape xml entities if needed
            cleaned = stripped.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
            # Restore simple bold/italic tags
            cleaned = cleaned.replace("&lt;b&gt;", "<b>").replace("&lt;/b&gt;", "</b>")
            cleaned = cleaned.replace("&lt;i&gt;", "<i>").replace("&lt;/i&gt;", "</i>")
            story.append(Paragraph(cleaned, body_style))

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"Successfully generated: {filename}")

if __name__ == "__main__":
    build_full_report_pdf()
