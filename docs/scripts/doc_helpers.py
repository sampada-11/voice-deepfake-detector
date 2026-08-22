"""
doc_helpers.py
==============
Shared helpers for all DOCX generation scripts.
Handles consistent styling: fonts, margins, spacing, headings, captions.
"""
import os
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import docx

FIGURES_DIR = "docs/figures"
RESULTS_DIR = "results"

# ── Colours ──────────────────────────────────────────────────────────────────
HEADING_COLOR = RGBColor(0x1A, 0x3A, 0x6B)   # dark navy
TABLE_HEADER_BG = RGBColor(0x2E, 0x6D, 0xA4)  # blue

# ── Font config ───────────────────────────────────────────────────────────────
BODY_FONT    = "Times New Roman"
MONO_FONT    = "Courier New"

def new_doc():
    """Create a new Document with A4 page, correct margins, Normal style."""
    doc = Document()
    section = doc.sections[0]
    section.page_width  = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin    = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin   = Inches(1.25)
    section.right_margin  = Inches(1.25)

    # Normal style base
    style = doc.styles['Normal']
    font = style.font
    font.name = BODY_FONT
    font.size = Pt(12)
    pf = style.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = Pt(18)   # 1.5 × 12pt
    pf.space_before = Pt(0)
    pf.space_after  = Pt(6)

    _add_page_number(doc)
    return doc


def _add_page_number(doc):
    """Add page number to footer (centered)."""
    section = doc.sections[0]
    footer = section.footer
    para = footer.paragraphs[0]
    para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    para.clear()
    run = para.add_run()
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = 'PAGE'
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run.font.size = Pt(10)
    run.font.name = BODY_FONT


def set_run_font(run, size=12, bold=False, italic=False, color=None, name=None):
    run.font.name  = name or BODY_FONT
    run.font.size  = Pt(size)
    run.font.bold  = bold
    run.font.italic = italic
    if color:
        run.font.color.rgb = color


def add_cover_page(doc, title, subtitle, department, university,
                   student_name, roll_number, guide_name,
                   college_name, academic_year):
    """Add a properly spaced professional cover page."""
    section = doc.sections[0]

    def centered(text, size, bold=False, space_after=0, space_before=0, color=None):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf = p.paragraph_format
        pf.space_before = Pt(space_before)
        pf.space_after  = Pt(space_after)
        pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
        run = p.add_run(text)
        set_run_font(run, size=size, bold=bold, color=color)
        return p

    # College name at top
    centered(college_name, 14, bold=True, space_before=6, space_after=4)
    centered(department, 12, bold=False, space_after=2)
    centered(university, 11, bold=False, space_after=24)

    # Horizontal rule
    p_hr = doc.add_paragraph()
    p_hr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_hr.paragraph_format.space_after = Pt(18)
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '12')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '1A3A6B')
    pBdr.append(bottom)
    p_hr._p.get_or_add_pPr().append(pBdr)

    # PROJECT REPORT label
    centered("A PROJECT REPORT", 12, bold=False, space_after=4)
    centered("Submitted in Partial Fulfillment of the Requirements", 11, space_after=2)
    centered("for the Degree of", 11, space_after=10)

    # Degree
    centered("Bachelor of Technology", 14, bold=True, space_after=2,
             color=HEADING_COLOR)
    centered("in", 12, space_after=2)
    centered("Artificial Intelligence and Data Science", 13, bold=True,
             space_after=24, color=HEADING_COLOR)

    # Title
    centered("─────────────────────────────────────────", 11, space_after=6)
    centered(title.upper(), 18, bold=True, space_after=6, color=HEADING_COLOR)
    centered(subtitle, 12, bold=False, space_after=6)
    centered("─────────────────────────────────────────", 11, space_after=24)

    # Student / guide block
    centered(f"Submitted by", 11, bold=False, space_after=2)
    centered(student_name, 13, bold=True, space_after=2, color=HEADING_COLOR)
    centered(f"Roll No: {roll_number}", 11, space_after=12)
    centered(f"Under the Guidance of", 11, bold=False, space_after=2)
    centered(guide_name, 12, bold=True, space_after=18)

    # Academic year
    centered(academic_year, 11, bold=False, space_after=6)

    # Second horizontal rule at bottom
    p_hr2 = doc.add_paragraph()
    p_hr2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_hr2.paragraph_format.space_after = Pt(0)
    pBdr2 = OxmlElement('w:pBdr')
    top2 = OxmlElement('w:top')
    top2.set(qn('w:val'), 'single')
    top2.set(qn('w:sz'), '12')
    top2.set(qn('w:space'), '1')
    top2.set(qn('w:color'), '1A3A6B')
    pBdr2.append(top2)
    p_hr2._p.get_or_add_pPr().append(pBdr2)

    doc.add_page_break()


def add_chapter_heading(doc, text):
    """Chapter title: 16pt bold centered, on new page, with style 'Heading 1'."""
    p = doc.add_heading('', level=1)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after  = Pt(16)
    run = p.add_run(text)
    run.font.name  = BODY_FONT
    run.font.size  = Pt(16)
    run.font.bold  = True
    run.font.color.rgb = HEADING_COLOR
    return p


def add_section(doc, text, level=2):
    """Section heading: Heading 2 = 13pt, Heading 3 = 12pt, both bold."""
    sizes = {2: 13, 3: 12, 4: 11}
    p = doc.add_heading('', level=level)
    pf = p.paragraph_format
    pf.space_before = Pt(10)
    pf.space_after  = Pt(4)
    run = p.add_run(text)
    run.font.name  = BODY_FONT
    run.font.size  = Pt(sizes.get(level, 12))
    run.font.bold  = True
    run.font.color.rgb = HEADING_COLOR
    return p


def add_body(doc, text, justify=True, space_after=6):
    """Add a body paragraph with proper font and spacing."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if justify else WD_ALIGN_PARAGRAPH.LEFT
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after  = Pt(space_after)
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = Pt(18)
    run = p.add_run(text)
    run.font.name = BODY_FONT
    run.font.size = Pt(12)
    return p


def add_bullet(doc, text, level=0):
    """Add a bullet point."""
    p = doc.add_paragraph(style='List Bullet')
    pf = p.paragraph_format
    pf.space_before = Pt(0)
    pf.space_after  = Pt(3)
    run = p.add_run(text)
    run.font.name = BODY_FONT
    run.font.size = Pt(11)
    return p


def add_figure(doc, filepath, caption, width_inches=5.8):
    """Insert a figure with consistent width and caption below."""
    if not os.path.exists(filepath):
        print(f"  WARNING: Figure not found: {filepath}")
        p = doc.add_paragraph(f"[Figure not available: {os.path.basename(filepath)}]")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        return

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(10)
    p_img.paragraph_format.space_after  = Pt(2)
    run = p_img.add_run()
    run.add_picture(filepath, width=Inches(width_inches))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after  = Pt(12)
    run_cap = p_cap.add_run(caption)
    run_cap.font.name   = BODY_FONT
    run_cap.font.size   = Pt(10)
    run_cap.font.italic = True
    run_cap.font.color.rgb = RGBColor(0x44, 0x44, 0x44)


def add_table(doc, headers, rows, caption=None):
    """Create a formatted table with shaded header row."""
    if caption:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after  = Pt(4)
        run = p.add_run(caption)
        run.font.name  = BODY_FONT
        run.font.size  = Pt(10)
        run.font.bold  = True
        run.font.italic = True

    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'

    # Header row
    hdr = table.rows[0]
    for i, h in enumerate(headers):
        cell = hdr.cells[i]
        cell.text = h
        for para in cell.paragraphs:
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in para.runs:
                run.font.bold  = True
                run.font.name  = BODY_FONT
                run.font.size  = Pt(10)
                run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        # Blue background
        tc_pr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'), 'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'), '2E6DA4')
        tc_pr.append(shd)

    # Data rows
    for r_idx, row_data in enumerate(rows):
        row = table.rows[r_idx + 1]
        bg = 'EBF2FA' if r_idx % 2 == 0 else 'FFFFFF'
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.text = str(val)
            for para in cell.paragraphs:
                para.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
                for run in para.runs:
                    run.font.name = BODY_FONT
                    run.font.size = Pt(10)
            tc_pr = cell._tc.get_or_add_tcPr()
            shd = OxmlElement('w:shd')
            shd.set(qn('w:val'), 'clear')
            shd.set(qn('w:color'), 'auto')
            shd.set(qn('w:fill'), bg)
            tc_pr.append(shd)

    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_after = Pt(12)
    return table


def add_equation(doc, text):
    """Add an equation-style paragraph (monospace, centered)."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.space_before = Pt(6)
    pf.space_after  = Pt(6)
    run = p.add_run(text)
    run.font.name = MONO_FONT
    run.font.size = Pt(11)
    run.font.italic = True
    return p


def add_page_break(doc):
    doc.add_page_break()


def add_toc_field(doc):
    """Add a TOC field that Word can update."""
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(4)
    run = p.add_run()
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = 'TOC \\o "1-3" \\h \\z \\u'
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'separate')
    fldChar2_end = OxmlElement('w:fldChar')
    fldChar2_end.set(qn('w:fldCharType'), 'end')
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar2_end)
