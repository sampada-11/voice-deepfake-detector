"""
generate_viva_guide.py
======================
Generates: docs/Voice_Deepfake_Detector_Project_Understanding_Guide.docx

A practical, readable viva prep guide — NOT a formal report.
~20-30 pages, conversational tone, practical examples, teacher Q&A.
"""
import sys, os
sys.path.insert(0, os.path.abspath("."))
sys.path.insert(0, os.path.abspath("docs/scripts"))

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

FIG = "docs/figures"

# ── Colours ──────────────────────────────────────────────────────────────────
NAVY   = RGBColor(0x1A, 0x3C, 0x6E)
BLUE   = RGBColor(0x2E, 0x6D, 0xA4)
ORANGE = RGBColor(0xC0, 0x50, 0x00)
GREEN  = RGBColor(0x1A, 0x6B, 0x3A)
GRAY   = RGBColor(0x55, 0x55, 0x55)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)

BODY_FONT = "Calibri"
HEAD_FONT = "Calibri"

# ─────────────────────────────────────────────────────────────────────────────
# Document setup
# ─────────────────────────────────────────────────────────────────────────────
def new_doc():
    doc = Document()
    section = doc.sections[0]
    section.page_width   = Cm(21.0)
    section.page_height  = Cm(29.7)
    section.top_margin   = Inches(0.9)
    section.bottom_margin = Inches(0.9)
    section.left_margin  = Inches(1.1)
    section.right_margin = Inches(1.1)

    style = doc.styles['Normal']
    style.font.name = BODY_FONT
    style.font.size = Pt(11.5)
    pf = style.paragraph_format
    pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    pf.line_spacing = Pt(15.5)   # ~1.15 × 13.5
    pf.space_before = Pt(0)
    pf.space_after  = Pt(5)

    _add_footer(doc)
    return doc


def _add_footer(doc):
    section = doc.sections[0]
    footer = section.footer
    para = footer.paragraphs[0]
    para.clear()
    para.alignment = WD_ALIGN_PARAGRAPH.RIGHT

    run_title = para.add_run("ScamShield — Viva Prep Guide    |    Page ")
    run_title.font.name = BODY_FONT
    run_title.font.size = Pt(8.5)
    run_title.font.color.rgb = GRAY

    fldChar1 = OxmlElement('w:fldChar'); fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText'); instrText.set(qn('xml:space'), 'preserve'); instrText.text = 'PAGE'
    fldChar2 = OxmlElement('w:fldChar'); fldChar2.set(qn('w:fldCharType'), 'end')
    run_page = para.add_run()
    run_page.font.name = BODY_FONT; run_page.font.size = Pt(8.5); run_page.font.color.rgb = GRAY
    run_page._r.append(fldChar1); run_page._r.append(instrText); run_page._r.append(fldChar2)


# ─────────────────────────────────────────────────────────────────────────────
# Paragraph helpers
# ─────────────────────────────────────────────────────────────────────────────
def part_heading(doc, part_num, title):
    """Big part heading — starts new page."""
    doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after  = Pt(4)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE

    r1 = p.add_run(f"PART {part_num}  —  ")
    r1.font.name = HEAD_FONT; r1.font.size = Pt(15); r1.font.bold = True
    r1.font.color.rgb = ORANGE

    r2 = p.add_run(title.upper())
    r2.font.name = HEAD_FONT; r2.font.size = Pt(15); r2.font.bold = True
    r2.font.color.rgb = NAVY

    # horizontal rule after
    hr = doc.add_paragraph()
    hr.paragraph_format.space_before = Pt(0)
    hr.paragraph_format.space_after  = Pt(10)
    pBdr = OxmlElement('w:pBdr')
    bot = OxmlElement('w:bottom')
    bot.set(qn('w:val'),'single'); bot.set(qn('w:sz'),'12')
    bot.set(qn('w:space'),'1'); bot.set(qn('w:color'),'2E6DA4')
    pBdr.append(bot); hr._p.get_or_add_pPr().append(pBdr)


def section_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after  = Pt(3)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    run = p.add_run(text)
    run.font.name = HEAD_FONT; run.font.size = Pt(13)
    run.font.bold = True; run.font.color.rgb = NAVY


def sub_heading(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after  = Pt(2)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    run = p.add_run(text)
    run.font.name = HEAD_FONT; run.font.size = Pt(11.5)
    run.font.bold = True; run.font.color.rgb = BLUE


def body(doc, text, space_after=5, bold_kw=None):
    """Body paragraph. bold_kw can be a list of strings to bold inline."""
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing = Pt(15.5)
    if bold_kw:
        parts = [text]
        for kw in bold_kw:
            new_parts = []
            for part in parts:
                if isinstance(part, str):
                    segs = part.split(kw)
                    for i, seg in enumerate(segs):
                        new_parts.append(seg)
                        if i < len(segs) - 1:
                            new_parts.append((kw, True))
                else:
                    new_parts.append(part)
            parts = new_parts
        for part in parts:
            if isinstance(part, tuple):
                r = p.add_run(part[0])
                r.font.bold = True
            else:
                r = p.add_run(part)
            r.font.name = BODY_FONT; r.font.size = Pt(11.5)
    else:
        run = p.add_run(text)
        run.font.name = BODY_FONT; run.font.size = Pt(11.5)
    return p


def bullet(doc, text, indent=0.3, bold_prefix=None):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(indent)
    p.paragraph_format.first_line_indent = Inches(-0.2)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
    p.paragraph_format.line_spacing = Pt(14.5)
    if bold_prefix:
        r1 = p.add_run(f"• {bold_prefix}  ")
        r1.font.bold = True; r1.font.name = BODY_FONT; r1.font.size = Pt(11.5)
        r2 = p.add_run(text)
        r2.font.name = BODY_FONT; r2.font.size = Pt(11.5)
    else:
        r = p.add_run(f"• {text}")
        r.font.name = BODY_FONT; r.font.size = Pt(11.5)


def code_line(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent  = Inches(0.3)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after  = Pt(2)
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    run = p.add_run(text)
    run.font.name = "Courier New"; run.font.size = Pt(10)
    run.font.color.rgb = RGBColor(0x20, 0x20, 0x80)


def flow_box(doc, steps, title=None, width_inches=4.0):
    """Render a compact left-aligned flow diagram as a table column."""
    if title:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after  = Pt(2)
        r = p.add_run(title)
        r.font.name = HEAD_FONT; r.font.size = Pt(10.5); r.font.bold = True; r.font.color.rgb = NAVY

    tbl = doc.add_table(rows=len(steps)*2 - 1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
    for i, step in enumerate(steps):
        row_idx = i * 2
        cell = tbl.rows[row_idx].cells[0]
        cell.width = Inches(width_inches)
        # shade alternating
        fill = '2E6DA4' if i % 2 == 0 else '5B9BD5'
        _shade_cell(cell, fill)
        para = cell.paragraphs[0]
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.paragraph_format.space_before = Pt(3)
        para.paragraph_format.space_after  = Pt(3)
        run = para.add_run(step)
        run.font.name = HEAD_FONT; run.font.size = Pt(10); run.font.bold = True
        run.font.color.rgb = WHITE

        if i < len(steps) - 1:
            arrow_cell = tbl.rows[row_idx+1].cells[0]
            arrow_cell.width = Inches(width_inches)
            ap = arrow_cell.paragraphs[0]
            ap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            ap.paragraph_format.space_before = Pt(0)
            ap.paragraph_format.space_after  = Pt(0)
            ar = ap.add_run("↓")
            ar.font.size = Pt(11); ar.font.bold = True
            ar.font.color.rgb = NAVY

    p_after = doc.add_paragraph()
    p_after.paragraph_format.space_after = Pt(8)


def _shade_cell(cell, hex_color):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tc_pr.append(shd)


def callout(doc, label, text, bg='EBF2FA', label_color=None):
    """A shaded single-row table used as a callout / highlight box."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
    cell = tbl.rows[0].cells[0]
    _shade_cell(cell, bg)
    para = cell.paragraphs[0]
    para.paragraph_format.space_before = Pt(4)
    para.paragraph_format.space_after  = Pt(4)
    if label:
        r1 = para.add_run(f"{label}  ")
        r1.font.name = HEAD_FONT; r1.font.size = Pt(10.5); r1.font.bold = True
        r1.font.color.rgb = label_color or NAVY
    r2 = para.add_run(text)
    r2.font.name = BODY_FONT; r2.font.size = Pt(11)
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(6)


def teacher_box(doc, question, answer):
    """Shaded Q&A box — green header, white answer area."""
    tbl = doc.add_table(rows=2, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.LEFT

    q_cell = tbl.rows[0].cells[0]
    _shade_cell(q_cell, '1A6B3A')
    qp = q_cell.paragraphs[0]
    qp.paragraph_format.space_before = Pt(3); qp.paragraph_format.space_after = Pt(3)
    qr = qp.add_run(f"Q: {question}")
    qr.font.name = HEAD_FONT; qr.font.size = Pt(10.5); qr.font.bold = True
    qr.font.color.rgb = WHITE

    a_cell = tbl.rows[1].cells[0]
    _shade_cell(a_cell, 'F0FAF0')
    ap = a_cell.paragraphs[0]
    ap.paragraph_format.space_before = Pt(4); ap.paragraph_format.space_after = Pt(4)
    ar = ap.add_run(f"Answer:  {answer}")
    ar.font.name = BODY_FONT; ar.font.size = Pt(11)

    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(5)


def keyword_box(doc, keyword, simple, where_used, why, impact, teacher_line):
    """Formatted keyword entry."""
    sub_heading(doc, keyword)
    tbl = doc.add_table(rows=5, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
    tbl.style = 'Table Grid'

    labels = ["Simple meaning", "Where in our project", "Why we use it", "What happens", "Tell the teacher"]
    values = [simple, where_used, why, impact, f'"{teacher_line}"']
    colors = ['2E6DA4','1A3C6E','C05000','1A6B3A','555555']

    for i, (lbl, val) in enumerate(zip(labels, values)):
        row = tbl.rows[i]
        lc = row.cells[0]; vc = row.cells[1]

        _shade_cell(lc, colors[i])
        lp = lc.paragraphs[0]; lp.paragraph_format.space_before = Pt(3); lp.paragraph_format.space_after = Pt(3)
        lr = lp.add_run(lbl); lr.font.name = HEAD_FONT; lr.font.size = Pt(10); lr.font.bold = True; lr.font.color.rgb = WHITE

        vp = vc.paragraphs[0]; vp.paragraph_format.space_before = Pt(3); vp.paragraph_format.space_after = Pt(3)
        vr = vp.add_run(val); vr.font.name = BODY_FONT; vr.font.size = Pt(10.5)

        # Set label column width
        lc.width = Inches(1.5); vc.width = Inches(4.3)

    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(6)


def simple_table(doc, headers, rows, caption=None):
    if caption:
        cp = doc.add_paragraph()
        cp.paragraph_format.space_before = Pt(6); cp.paragraph_format.space_after = Pt(3)
        cr = cp.add_run(caption); cr.font.name = HEAD_FONT; cr.font.size = Pt(10); cr.font.bold = True; cr.font.italic = True
        cr.font.color.rgb = NAVY

    tbl = doc.add_table(rows=1+len(rows), cols=len(headers))
    tbl.style = 'Table Grid'; tbl.alignment = WD_TABLE_ALIGNMENT.LEFT

    for i, h in enumerate(headers):
        c = tbl.rows[0].cells[i]; _shade_cell(c, '1A3C6E')
        p = c.paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(3); p.paragraph_format.space_after = Pt(3)
        r = p.add_run(h); r.font.name = HEAD_FONT; r.font.size = Pt(10); r.font.bold = True; r.font.color.rgb = WHITE

    for ri, row_data in enumerate(rows):
        bg = 'EBF5FF' if ri % 2 == 0 else 'FFFFFF'
        for ci, val in enumerate(row_data):
            c = tbl.rows[ri+1].cells[ci]; _shade_cell(c, bg)
            p = c.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if ci == 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(2)
            r = p.add_run(str(val)); r.font.name = BODY_FONT; r.font.size = Pt(10.5)

    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(8)


def add_figure(doc, filepath, caption, width_inches=5.8):
    if not os.path.exists(filepath):
        p = doc.add_paragraph(f"[Figure: {os.path.basename(filepath)} — file not found]")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER; return
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8); p_img.paragraph_format.space_after = Pt(2)
    p_img.add_run().add_picture(filepath, width=Inches(width_inches))
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(10)
    cr = p_cap.add_run(caption); cr.font.name = BODY_FONT; cr.font.size = Pt(9.5)
    cr.font.italic = True; cr.font.color.rgb = GRAY


# ═══════════════════════════════════════════════════════════════════════════════
# BUILD THE GUIDE
# ═══════════════════════════════════════════════════════════════════════════════
def build():
    doc = new_doc()

    # ── TITLE PAGE ────────────────────────────────────────────────────────────
    for _ in range(2): doc.add_paragraph()
    tp = doc.add_paragraph()
    tp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tp.paragraph_format.space_after = Pt(6)
    tr1 = tp.add_run("ScamShield\n")
    tr1.font.name = HEAD_FONT; tr1.font.size = Pt(26); tr1.font.bold = True; tr1.font.color.rgb = NAVY
    tr2 = tp.add_run("Project Understanding & Viva Preparation Guide")
    tr2.font.name = HEAD_FONT; tr2.font.size = Pt(16); tr2.font.bold = False; tr2.font.color.rgb = BLUE

    doc.add_paragraph()
    callout(doc, "Who is this for?",
            "This guide is for a student who needs to understand and explain this project to a teacher. "
            "Read it once — you will be able to answer any question about this project confidently.",
            bg='FFF3E0', label_color=ORANGE)

    callout(doc, "What this is NOT:",
            "This is not a formal B.Tech report, research paper, or thesis. "
            "It is a practical explanation guide written in plain language.",
            bg='FCE4EC', label_color=RGBColor(0xB0, 0x00, 0x20))

    # TOC placeholder
    doc.add_paragraph()
    toc_p = doc.add_paragraph()
    toc_p.paragraph_format.space_before = Pt(10)
    tr = toc_p.add_run("TABLE OF CONTENTS")
    tr.font.name = HEAD_FONT; tr.font.size = Pt(13); tr.font.bold = True; tr.font.color.rgb = NAVY

    toc_items = [
        "Part 1  —  Understand the Project in 5 Minutes",
        "Part 2  —  Why This Project Exists",
        "Part 3  —  How the Project Works (Step by Step)",
        "Part 4  —  System Architecture",
        "Part 5  —  The Dataset",
        "Part 6  —  Feature Engineering",
        "Part 7  —  Technical Keywords Dictionary",
        "Part 8  —  Why These Three Models?",
        "Part 9  —  Why SVM + RBF?",
        "Part 10 —  Model Evaluation Explained",
        "Part 11 —  Conversion-Aware Evaluation",
        "Part 12 —  The Flask Application",
        "Part 13 —  The Database",
        "Part 14 —  Real Project Flow (Complete Example)",
        "Part 15 —  Results and What They Actually Mean",
        "Part 16 —  Limitations",
        "Part 17 —  Viva Q&A",
        "Part 18 —  Final Mental Model",
    ]
    for item in toc_items:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(f"  {item}"); r.font.name = BODY_FONT; r.font.size = Pt(11)

    # ══════════════════════════════════════════════════════════════════════════
    # PART 1 — UNDERSTAND IN 5 MINUTES
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 1, "Understand the Project in 5 Minutes")

    body(doc, "Let us start with the complete picture before we dive into any details.")

    section_heading(doc, "What is the project?")
    body(doc,
         "ScamShield is an AI-powered scam defense and voice deepfake detection web application that takes an audio file as input and tells you "
         "whether the voice in it is a genuine human recording or an AI-generated synthetic voice. "
         "The classification is done using a classical machine learning model (SVM) trained on acoustic features "
         "extracted from real and fake audio samples.",
         bold_kw=["ScamShield", "genuine human recording", "AI-generated synthetic voice", "SVM", "acoustic features"])

    section_heading(doc, "What goes in, what comes out?")
    body(doc, "Input:   A WAV, MP3, OGG, or FLAC audio file (minimum 0.5 seconds).")
    body(doc, "Output:  REAL or FAKE, plus a confidence score (0–100%).")

    section_heading(doc, "The complete prediction pipeline at a glance")
    flow_box(doc, [
        "Audio file uploaded by user",
        "Flask validates format and duration ≥ 0.5 s",
        "librosa extracts 36 acoustic features",
        "StandardScaler normalises the 36 values",
        "SVM (RBF) classifies: REAL or FAKE",
        "Confidence score from predict_proba()",
        "Result saved to SQLite history database",
        "JSON response → Browser shows result",
    ], title="End-to-End Prediction Flow", width_inches=4.2)

    section_heading(doc, "What ML model is used?")
    body(doc,
         "Support Vector Machine (SVM) with an RBF (Radial Basis Function) kernel — wrapped in a scikit-learn Pipeline "
         "with a StandardScaler that normalises the features first. The trained pipeline is saved in a file called "
         "detector.pkl (size: ~93 KB).",
         bold_kw=["Support Vector Machine", "RBF", "StandardScaler", "detector.pkl"])

    section_heading(doc, "What makes our approach different?")
    body(doc,
         "Instead of feeding raw audio into a large neural network, we manually convert audio into 36 measurable numbers "
         "(acoustic features) and use a classical ML model to classify those numbers. "
         "This is lightweight, interpretable, and runs on any standard computer without a GPU.",
         bold_kw=["36 measurable numbers", "classical ML model", "interpretable"])

    section_heading(doc, "Headline results")
    simple_table(doc,
        ["Evaluation Type", "Model", "Accuracy", "F1", "ROC-AUC"],
        [
            ["Standard Random Split", "SVM (RBF)  ← final model", "98.41%", "98.39%", "99.27%"],
            ["Conversion-Aware (harder)", "SVM (RBF)", "96.59%", "96.65%", "99.31%"],
            ["Deployment Smoke Test (6 samples)", "SVM (RBF)", "83.3%", "—", "—"],
        ],
        caption="Key Results Summary — Do NOT confuse these three numbers")

    callout(doc, "⚠ Important distinction:",
            "98.41% is the official model accuracy on 252 held-out test samples. "
            "96.59% is from a harder conversion-aware test. "
            "83.3% is from just 6 samples — it is an integration check, NOT the model accuracy.",
            bg='FFF3E0', label_color=ORANGE)

    # ══════════════════════════════════════════════════════════════════════════
    # PART 2 — WHY THIS PROJECT EXISTS
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 2, "Why This Project Exists")

    section_heading(doc, "What is an AI-generated voice?")
    body(doc,
         "Modern AI systems can take a recording of someone's voice and use it to produce new audio that sounds "
         "exactly like that person — even saying things they never actually said. This is called a voice deepfake. "
         "It uses voice conversion technology, which transforms one person's voice to sound like another person.",
         bold_kw=["voice deepfake", "voice conversion"])

    section_heading(doc, "Why is this a problem?")
    body(doc, "Voice deepfakes can be used to:")
    for item in [
        "Impersonate someone in a phone call to commit fraud",
        "Fabricate audio of politicians or executives saying false things",
        "Bypass voice-based authentication systems",
        "Spread misinformation at scale",
    ]:
        bullet(doc, item)

    section_heading(doc, "What is our project trying to solve?")
    body(doc,
         "Suppose someone sends you a 5-second voice recording. "
         "Is it a genuine recording of a real person, or was it generated by an AI? "
         "Our system answers that question automatically. "
         "You upload the audio, and the system tells you: REAL or FAKE.")

    section_heading(doc, "Why is detection difficult?")
    body(doc,
         "Modern voice conversion systems can produce very convincing fakes. The difference between a real voice "
         "and a converted voice is often subtle — you cannot easily hear it. "
         "However, the acoustic measurements of the audio signal carry hidden clues. "
         "Our model learns to detect those clues.")

    section_heading(doc, "Our core idea in one sentence")
    callout(doc, "Core idea:",
            "Convert audio into 36 measurable acoustic characteristics, "
            "then train a machine to learn what 'real' and 'fake' sound like in those measurements.",
            bg='E8F5E9', label_color=GREEN)

    # ══════════════════════════════════════════════════════════════════════════
    # PART 3 — HOW THE PROJECT WORKS
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 3, "How the Project Works — Step by Step")

    steps = [
        ("STEP 1 — Audio Upload",
         "The user visits the dashboard page in a browser and uploads an audio file. "
         "Flask (the web framework running on the server) receives the file. "
         "It saves it temporarily with a safe, sanitised filename inside the uploads/ folder.",
         "Flask, werkzeug.secure_filename, HTTP multipart upload"),

        ("STEP 2 — Format and Duration Validation",
         "Before doing anything else, we check two things. First, is the file extension allowed? "
         "(Only WAV, MP3, OGG, FLAC are accepted.) Second, is the audio at least 0.5 seconds long? "
         "Very short clips produce too few STFT frames to give reliable statistical averages. "
         "If the audio is too short, an error is returned and the file is deleted.",
         "soundfile.info(), duration check in feature_extraction.py"),

        ("STEP 3 — Audio Loading and Preprocessing",
         "The audio file is loaded using librosa. "
         "If it is stereo (two channels), it is converted to mono (one channel) automatically. "
         "If the sampling rate is not 16,000 Hz, it is resampled to 16,000 Hz. "
         "This ensures all audio is in a consistent format regardless of the original recording.",
         "librosa.load(sr=None, mono=True), librosa.resample()"),

        ("STEP 4 — Feature Extraction",
         "The core of the system. librosa analyses the audio and calculates 36 acoustic feature values. "
         "These 36 numbers describe the acoustic characteristics of the audio clip "
         "(spectral shape, brightness, energy, voicing patterns). "
         "The same 36 features were used during training.",
         "librosa.feature.mfcc, spectral_centroid, spectral_bandwidth, spectral_rolloff, zero_crossing_rate, rms"),

        ("STEP 5 — Feature Scaling",
         "The 36 numbers have very different scales — MFCC values can be in the hundreds, "
         "while ZCR values are fractions below 1. "
         "StandardScaler transforms each feature so they all have mean=0 and standard deviation=1. "
         "The SVM needs this so that no single large-valued feature dominates the decision.",
         "sklearn StandardScaler (inside the trained Pipeline)"),

        ("STEP 6 — SVM Classification",
         "The normalised 36-number vector is passed to the trained SVM. "
         "The SVM finds which side of the decision boundary the input falls on "
         "and returns either 0 (REAL) or 1 (FAKE).",
         "sklearn SVC(kernel='rbf', probability=True)"),

        ("STEP 7 — Confidence Score",
         "Because we trained the SVM with probability=True, it can also produce probability estimates "
         "using a method called Platt scaling. "
         "The probability of the predicted class is returned as the confidence score (0–100%). "
         "Note: this is the model's internal estimate, not a guaranteed real-world probability.",
         "predict_proba() from the sklearn Pipeline"),

        ("STEP 8 — Database Logging",
         "The result (filename, prediction, confidence, timestamp) is stored in a SQLite database "
         "so the user can see their detection history later.",
         "Python sqlite3 module, detections.db"),

        ("STEP 9 — File Cleanup",
         "The temporary uploaded audio file is immediately deleted after the result is saved. "
         "No audio is permanently stored on the server.",
         "os.remove(filepath)"),

        ("STEP 10 — JSON Response to Browser",
         "Flask sends a JSON response back to the browser containing the result, confidence, "
         "filename, and audio duration. The JavaScript frontend reads this and displays the result.",
         "Flask jsonify(), JavaScript fetch() API"),
    ]

    for title, explanation, tech in steps:
        sub_heading(doc, title)
        body(doc, explanation)
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        r1 = p.add_run("Technology:  "); r1.font.bold = True; r1.font.name = BODY_FONT; r1.font.size = Pt(10.5); r1.font.color.rgb = BLUE
        r2 = p.add_run(tech); r2.font.name = "Courier New"; r2.font.size = Pt(10); r2.font.color.rgb = RGBColor(0x20,0x20,0x80)

    # ══════════════════════════════════════════════════════════════════════════
    # PART 4 — ARCHITECTURE
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 4, "System Architecture")

    body(doc, "The system has three main layers: a frontend (what the user sees in the browser), "
         "a backend (Flask Python server), and a data layer (the trained model file and the SQLite database). "
         "Here is the system architecture:")

    add_figure(doc, f"{FIG}/01_system_architecture.png",
               "Figure 4.1 — Complete system architecture of ScamShield", 5.8)

    section_heading(doc, "What every component does")

    simple_table(doc,
        ["Component", "What it is", "What it does"],
        [
            ["Browser (User)", "Chrome/Firefox on user's computer", "Uploads audio, sees result"],
            ["Frontend (HTML/CSS/JS)", "dashboard.html + main.js + style.css", "File picker, progress bar, result card"],
            ["Flask Backend (app.py)", "Python web server", "Handles upload, runs ML, returns JSON"],
            ["librosa + soundfile", "Python audio libraries", "Loads audio, computes 36 features"],
            ["StandardScaler", "Part of detector.pkl", "Normalises 36 numbers before SVM"],
            ["SVM (RBF)", "Part of detector.pkl", "Classifies REAL or FAKE"],
            ["detector.pkl", "Serialised ML pipeline file", "The trained, saved model (~93 KB)"],
            ["model_metadata.json", "Config file", "Stores feature names in correct order"],
            ["SQLite (detections.db)", "Database file", "Stores every detection result"],
            ["uploads/ folder", "Temporary directory", "Holds audio only during processing"],
        ],
        caption="Table 4.1 — System Components")

    # ══════════════════════════════════════════════════════════════════════════
    # PART 5 — DATASET
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 5, "The Dataset")

    section_heading(doc, "Dataset name and source")
    body(doc,
         "We use the DeepVoice dataset, published on HuggingFace under the identifier "
         "SpeechAntiSpoofingBenchmarks/DeepVoice. "
         "It is a speech anti-spoofing benchmark dataset designed for exactly this type of research.",
         bold_kw=["DeepVoice", "SpeechAntiSpoofingBenchmarks/DeepVoice"])

    section_heading(doc, "What is REAL? What is FAKE?")
    body(doc,
         "REAL samples (labelled bonafide) are genuine recordings of human voices — actual people speaking. "
         "FAKE samples (labelled spoof) are voice conversion outputs — a real person's voice was passed through "
         "an AI voice conversion system to sound like a different target speaker. "
         "The audio content is real speech, but the voice characteristics have been altered by AI.")

    section_heading(doc, "What is a voice conversion pair?")
    body(doc,
         "Each fake sample is identified by a source_stem value that tells us which source-to-target "
         "voice conversion system generated it. For example, conversion pair A might mean 'source speaker X "
         "converted to sound like speaker Y using system Z'. "
         "There are multiple unique conversion pairs in the dataset.")

    section_heading(doc, "Dataset size and imbalance")
    simple_table(doc,
        ["Version", "REAL samples", "FAKE samples", "Total", "Notes"],
        [
            ["Original dataset", "628", "4,425", "5,053", "Heavily imbalanced (87.6% FAKE)"],
            ["Balanced modeling dataset", "628", "628", "1,256", "Used for training and evaluation"],
        ],
        caption="Table 5.1 — Dataset Before and After Balancing")

    body(doc,
         "The original dataset has 7 times more FAKE samples than REAL. If we trained on it directly, "
         "the model would have a bias — it would tend to predict FAKE just because FAKE samples dominate. "
         "To fix this, we randomly selected 628 FAKE samples from the available 4,425, "
         "giving us exactly 628 REAL and 628 FAKE — a perfectly balanced training set.",
         bold_kw=["628 FAKE samples", "628 REAL and 628 FAKE"])

    section_heading(doc, "Audio characteristics")
    body(doc, "All audio was standardised to:  16,000 Hz sampling rate  •  Mono (single channel)  •  FLAC format (from HuggingFace)")
    body(doc, "Minimum duration threshold:  0.5 seconds.   Average duration in the dataset:  ~6 seconds.")

    section_heading(doc, "Raw audio vs feature data — a key distinction")
    body(doc,
         "The machine learning model never 'listens to' raw audio. It only sees numbers. "
         "Here is what happens:")

    flow_box(doc, [
        "Raw audio file (waveform — millions of numbers)",
        "librosa processes the waveform",
        "36 acoustic feature values extracted",
        "These 36 numbers → features.csv (1,256 rows × 36 columns)",
        "ML model trains and predicts on these 36 numbers",
    ], title="From raw audio to machine learning", width_inches=4.5)

    body(doc, "The file data/features.csv contains one row per audio sample, with 36 feature columns. "
         "This is what the model actually uses — not the audio files themselves.")

    # ══════════════════════════════════════════════════════════════════════════
    # PART 6 — FEATURE ENGINEERING
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 6, "Feature Engineering")

    section_heading(doc, "What is feature engineering?")
    body(doc,
         "Feature engineering is the process of converting raw data into a set of meaningful numbers "
         "that a machine learning model can work with. "
         "In our case, the raw data is an audio waveform (just a list of amplitude values over time). "
         "We convert it into 36 descriptive acoustic measurements.",
         bold_kw=["Feature engineering", "36 descriptive acoustic measurements"])

    body(doc,
         "Why 36? We extract 13 MFCC means, 13 MFCC standard deviations, "
         "and 2 statistics (mean + std) each for spectral centroid, spectral bandwidth, "
         "spectral rolloff, zero crossing rate, and RMS energy. "
         "That is 26 + 2 + 2 + 2 + 2 + 2 = 36.")

    add_figure(doc, f"{FIG}/04_feature_extraction.png",
               "Figure 6.1 — The 36-feature extraction pipeline from audio waveform", 5.8)

    section_heading(doc, "Feature families explained")

    sub_heading(doc, "MFCC — Mel-Frequency Cepstral Coefficients  (26 features)")
    body(doc,
         "WHAT: MFCCs describe the shape of the sound's frequency spectrum — essentially the 'colour' or 'texture' "
         "of a voice. They are computed by filtering the audio through a bank of frequency filters modelled "
         "on human hearing, then compressing the result.",
         bold_kw=["shape of the sound's frequency spectrum"])
    body(doc,
         "WHY USEFUL: Voice conversion changes the spectral shape of speech to match the target speaker. "
         "MFCCs directly capture this spectral shape, so they are very sensitive to conversion artifacts.")
    body(doc,
         "IN OUR PROJECT: librosa computes 13 MFCC values per short time frame (~30 ms). "
         "We summarise the whole clip by taking the mean and standard deviation of each of the 13 coefficients "
         "across all frames. This gives us 26 features (13 means + 13 stds).")
    body(doc,
         "WHAT THE MODEL DOES: The SVM uses these 26 numbers as part of the 36-dimensional input vector "
         "to find the decision boundary between REAL and FAKE.",
         bold_kw=["26 numbers"])

    sub_heading(doc, "Spectral Centroid  (2 features)")
    body(doc,
         "WHAT: The 'centre of mass' of the audio's frequency spectrum. "
         "A high centroid means the audio has more energy in high frequencies (brighter). "
         "A low centroid means more low-frequency energy (darker/warmer).")
    body(doc,
         "WHY USEFUL: Voice conversion may shift the frequency distribution. "
         "The mean and std of the centroid across the clip capture this shift.")
    body(doc, "FEATURES: spectral_centroid_mean, spectral_centroid_std")

    sub_heading(doc, "Spectral Bandwidth  (2 features)")
    body(doc,
         "WHAT: How widely the energy is spread around the spectral centroid. "
         "A narrow bandwidth means the sound is more tonal; a wide bandwidth means it is more noise-like.")
    body(doc, "FEATURES: spectral_bandwidth_mean, spectral_bandwidth_std")

    sub_heading(doc, "Spectral Rolloff  (2 features)")
    body(doc,
         "WHAT: The frequency below which 85% of the audio's total energy lies. "
         "It distinguishes high-energy versus low-energy parts of the spectrum.")
    body(doc,
         "WHY USEFUL: Voice conversion sometimes fails to perfectly reproduce high-frequency energy. "
         "The rolloff frequency is sensitive to this.")
    body(doc, "FEATURES: spectral_rolloff_mean, spectral_rolloff_std")

    sub_heading(doc, "Zero Crossing Rate (ZCR)  (2 features)")
    body(doc,
         "WHAT: How many times per frame the audio waveform crosses the zero-amplitude line. "
         "Voiced speech (vowels) has low ZCR; unvoiced speech (fricatives like 's') has high ZCR.")
    body(doc,
         "WHY USEFUL: Synthetic voice conversion may produce different voicing dynamics. "
         "ZCR is a simple but useful signal characteristic.")
    body(doc, "FEATURES: zcr_mean, zcr_std")

    sub_heading(doc, "RMS Energy  (2 features)")
    body(doc,
         "WHAT: The Root Mean Square energy — essentially the loudness or volume level of each frame. "
         "RMS mean measures average loudness; RMS std measures how much loudness varies over the clip.")
    body(doc, "FEATURES: rms_mean, rms_std")

    sub_heading(doc, "Why mean and standard deviation?")
    body(doc,
         "Each feature (MFCC, centroid, etc.) is computed per short frame (~30 ms). "
         "A 6-second audio clip has about 200 frames. We cannot pass a variable-length sequence to the SVM. "
         "So we summarise each feature with its mean (average value across all frames) "
         "and standard deviation (how much it varies). "
         "This gives us a fixed-length 36-number vector regardless of audio duration.",
         bold_kw=["mean", "standard deviation", "fixed-length 36-number vector"])

    section_heading(doc, "Feature summary table")
    simple_table(doc,
        ["Feature Group", "Features", "Count", "What it captures"],
        [
            ["MFCC means", "mfcc_mean_01 to mfcc_mean_13", "13", "Average spectral shape per coefficient"],
            ["MFCC stds", "mfcc_std_01 to mfcc_std_13", "13", "Temporal variation in spectral shape"],
            ["Spectral Centroid", "mean + std", "2", "Spectral brightness / centre of energy"],
            ["Spectral Bandwidth", "mean + std", "2", "Spread of energy around centroid"],
            ["Spectral Rolloff", "mean + std", "2", "High-frequency vs low-frequency energy"],
            ["Zero Crossing Rate", "mean + std", "2", "Voiced vs unvoiced speech dynamics"],
            ["RMS Energy", "mean + std", "2", "Loudness and its variability"],
            ["TOTAL", "—", "36", "Full feature vector per audio clip"],
        ],
        caption="Table 6.1 — 36-Feature Vector Summary")

    # ══════════════════════════════════════════════════════════════════════════
    # PART 7 — KEYWORD DICTIONARY
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 7, "Technical Keywords Dictionary")

    body(doc,
         "This section explains every important technical keyword in the project. "
         "For each keyword: what it means, where we use it, why, what it does, "
         "and what to say to the teacher.")

    # Core technologies
    section_heading(doc, "Core Technologies")

    keyword_box(doc, "Python",
        "A popular programming language known for its simplicity and powerful libraries",
        "The entire project — app.py, feature extraction, model training, database — is written in Python",
        "It has mature ML libraries (scikit-learn, librosa) that made development fast",
        "Everything in our project runs on Python",
        "We chose Python because it has the best library support for machine learning and audio processing")

    keyword_box(doc, "Flask",
        "A lightweight Python web framework for building web applications and APIs",
        "app.py is a Flask application; it handles all HTTP requests (upload, history, pages)",
        "It is simple, fast to set up, and sufficient for a demonstration web app",
        "Without Flask, there would be no web interface — users could not upload files through a browser",
        "Flask is our backend web framework that receives audio uploads and returns predictions as JSON")

    keyword_box(doc, "API / HTTP / JSON",
        "API = Application Programming Interface. HTTP = how browsers talk to servers. JSON = data format",
        "The /analyze endpoint is a REST API. Browser sends HTTP POST, server returns JSON",
        "It is the standard way for web frontends and backends to communicate",
        "The JavaScript frontend calls /analyze and reads the JSON response to show the result",
        "Our frontend calls a Flask API endpoint via HTTP and gets the result in JSON format")

    keyword_box(doc, "librosa",
        "A Python library for audio analysis and music information retrieval",
        "Used in feature_extraction.py to load audio, resample, and compute all 36 acoustic features",
        "It implements MFCC, spectral centroid, bandwidth, rolloff, ZCR, and RMS efficiently",
        "Without librosa, we would have to implement all signal processing from scratch",
        "librosa is the audio processing library that converts raw audio into our 36 features")

    keyword_box(doc, "soundfile",
        "A Python library for reading and writing audio files",
        "Used by librosa internally to load WAV/FLAC; also used directly for duration measurement",
        "Fast, supports multiple audio formats including FLAC from the HuggingFace dataset",
        "Enables us to measure audio duration before full loading",
        "soundfile reads the audio file format and reports duration before we load the full waveform")

    keyword_box(doc, "NumPy",
        "Python library for numerical computing with arrays",
        "All audio processing produces NumPy arrays; features are concatenated with np.concatenate()",
        "All ML libraries in Python (librosa, scikit-learn) accept NumPy arrays as input",
        "The 36-feature vector is a NumPy array of shape (36,)",
        "NumPy is the foundation — all our feature values are stored and manipulated as NumPy arrays")

    keyword_box(doc, "Pandas",
        "Python library for structured data (DataFrames — like Excel tables in code)",
        "At inference time, we wrap the 36-feature vector in a Pandas DataFrame with column names",
        "The scikit-learn Pipeline uses column names from the DataFrame to apply scaling in the right order",
        "Ensures the StandardScaler maps the right scaling parameters to the right features",
        "We use Pandas to create a named DataFrame so the model pipeline gets features in the correct order")

    keyword_box(doc, "Scikit-learn",
        "The most popular Python library for classical machine learning",
        "Used for StandardScaler, LogisticRegression, SVC, RandomForestClassifier, Pipeline, metrics",
        "Provides consistent, well-tested implementations of all ML components",
        "The entire training, evaluation, and inference pipeline uses scikit-learn",
        "Scikit-learn provides our machine learning algorithms, preprocessing, and evaluation tools")

    keyword_box(doc, "Joblib",
        "A Python library for efficient serialization of large Python objects",
        "Used to save (joblib.dump) and load (joblib.load) the trained pipeline as detector.pkl",
        "Handles large NumPy arrays (like SVM support vectors) more efficiently than pickle",
        "Allows the Flask app to load the trained model once at startup and reuse it for every request",
        "joblib saves and loads our trained model — without it, we would need to retrain every time")

    keyword_box(doc, "SQLite",
        "A file-based, serverless SQL database",
        "Stores detection history in detections.db — each row has filename, result, confidence, timestamp",
        "No database server needed; the entire database is a single file; perfect for a demo project",
        "Users can view their detection history through the /history page",
        "We use SQLite to store every detection result so the history page works")

    # Audio concepts
    section_heading(doc, "Audio Concepts")

    keyword_box(doc, "Sampling Rate (16,000 Hz / 16 kHz)",
        "The number of audio samples recorded per second. 16,000 Hz = 16,000 snapshots per second",
        "All audio in our pipeline is resampled to 16,000 Hz before feature extraction",
        "Ensures all audio is processed consistently regardless of the original recording rate",
        "librosa's feature functions produce consistent outputs when the sampling rate is fixed",
        "We resample all audio to 16 kHz so our feature extraction always produces comparable values")

    keyword_box(doc, "Mono Audio",
        "Single-channel audio (as opposed to stereo which has left and right channels)",
        "All audio is converted to mono before feature extraction",
        "Our features are defined for a single channel; stereo would require handling two channels separately",
        "Simplifies feature extraction and ensures all samples are comparable",
        "We convert to mono because our acoustic features are designed for single-channel audio")

    keyword_box(doc, "Waveform",
        "The raw audio signal — a series of numbers representing air pressure changes over time",
        "What librosa loads when we call librosa.load() — the raw floating-point amplitude values",
        "It is the starting point of all audio analysis",
        "We never pass the waveform directly to the ML model — we extract 36 features from it first",
        "The waveform is the raw audio data; we extract features from it rather than using it directly")

    # ML concepts
    section_heading(doc, "Machine Learning Concepts")

    keyword_box(doc, "Machine Learning / Supervised Learning",
        "Teaching a computer to make decisions from examples. Supervised = examples come with correct answers",
        "We show the model 1,256 labelled audio samples (628 REAL, 628 FAKE) and it learns patterns",
        "The model learns which acoustic feature patterns are associated with REAL and which with FAKE",
        "After training, the model can classify new, unseen audio based on what it learned",
        "We use supervised machine learning — we train the model on labelled examples of real and fake audio")

    keyword_box(doc, "Feature Vector",
        "A fixed-length array of numbers representing one data sample",
        "Each audio clip becomes a 36-number feature vector after extraction",
        "ML models need fixed-length numerical input; a feature vector is how we provide that",
        "The SVM makes its decision based entirely on this 36-number vector",
        "Each audio clip is represented as a 36-number feature vector that the SVM classifies")

    keyword_box(doc, "Training Data / Test Data",
        "Training data: examples the model learns from. Test data: examples used to evaluate the model",
        "80% of our 1,256 samples are used for training (1,004 samples); 20% for testing (252 samples)",
        "The test set was never seen during training — it gives an honest measure of real performance",
        "98.41% accuracy is measured on the 252 test samples that were never used in training",
        "We train on 80% of the data and test on a separate 20% to evaluate real performance")

    keyword_box(doc, "StandardScaler / Normalisation",
        "Transforms features so they all have mean=0 and standard deviation=1",
        "First step inside the detector.pkl Pipeline, applied before the SVM",
        "MFCC values (~hundreds) and ZCR values (~0.01) are on very different scales; "
        "SVM uses distances so large values would dominate without scaling",
        "After scaling, all 36 features contribute fairly to the SVM's distance calculations",
        "We use StandardScaler before SVM because our features have very different numerical ranges")

    keyword_box(doc, "Pipeline",
        "A scikit-learn object that chains multiple processing steps (e.g. scaler → classifier) into one",
        "detector.pkl is a Pipeline: step 1 = StandardScaler, step 2 = SVC",
        "Guarantees that the same scaling used at training time is automatically applied at inference time",
        "Prevents a common mistake called data leakage (accidentally using test data statistics for scaling)",
        "The sklearn Pipeline ensures the scaler and SVM are always used together in the correct order")

    keyword_box(doc, "Model Serialisation",
        "Saving a trained model to a file so it can be loaded and used later without retraining",
        "joblib.dump(pipeline, 'models/detector.pkl') saves the trained pipeline to a ~93 KB file",
        "We cannot retrain the model every time someone uploads audio — it must be pre-trained and saved",
        "The Flask app loads detector.pkl once at startup and uses it for every request",
        "We serialise the model so Flask can load it and use it for predictions without retraining")

    keyword_box(doc, "Inference / Prediction",
        "Using a trained model to classify new, unseen data",
        "Every time a user uploads audio, the Flask backend runs inference using the loaded model",
        "After training, the model is frozen; inference is just applying the learned decision boundary",
        "The model predicts REAL or FAKE in milliseconds on a standard CPU",
        "Inference is the act of running a new audio sample through the trained model to get a prediction")

    keyword_box(doc, "Confidence Score",
        "A number (0–100%) indicating how certain the model is about its prediction",
        "Generated by predict_proba() from the SVM pipeline, reported in the JSON response",
        "Platt scaling converts SVM decision values into probability-like estimates",
        "Higher confidence means the input is farther from the decision boundary on the predicted side",
        "The confidence score comes from the SVM's probability estimate, not a guaranteed real-world probability")

    # Models
    section_heading(doc, "Machine Learning Models")

    keyword_box(doc, "SVM — Support Vector Machine",
        "A classification algorithm that finds the optimal boundary between two classes",
        "Our final chosen model; the classifier in detector.pkl",
        "Achieved the best accuracy (98.41%) and ROC-AUC (99.27%) in our evaluation",
        "The SVM produces the prediction (REAL/FAKE) and confidence score for every upload",
        "SVM is our final model because it achieved the best performance on the DeepVoice dataset")

    keyword_box(doc, "RBF Kernel",
        "The mathematical function the SVM uses to measure similarity between samples in a high-dimensional space",
        "SVC(kernel='rbf') — the RBF kernel is used in our trained SVM",
        "The boundary between REAL and FAKE in 36D space is not a straight line; RBF handles this",
        "Allows the SVM to create curved, complex decision boundaries in the feature space",
        "We use RBF because the REAL/FAKE boundary in our 36D acoustic feature space is non-linear")

    keyword_box(doc, "Random Forest",
        "An ensemble of hundreds of decision trees; each tree votes and the majority wins",
        "One of the three models we trained and compared; n_estimators=200",
        "Provides a comparison baseline; does not require scaling; good accuracy (96.43%)",
        "Helped us confirm that SVM is the best model; also remained competitive in conversion-aware evaluation",
        "We trained Random Forest as a comparison — it scored 96.43% accuracy but SVM was better overall")

    keyword_box(doc, "Logistic Regression",
        "A linear classification algorithm that finds a straight-line boundary between classes",
        "One of the three models we trained and compared; max_iter=1000",
        "Provides a baseline; its lower accuracy (85.71%) tells us the boundary is not linear",
        "Confirmed that SVM with RBF is needed — a straight line cannot separate REAL from FAKE effectively",
        "Logistic Regression scored 85.71%, which tells us the data is not linearly separable — SVM is better")

    # Evaluation metrics
    section_heading(doc, "Evaluation Metrics")

    keyword_box(doc, "Accuracy",
        "Percentage of correct predictions out of all predictions",
        "SVM achieved 98.41% on the 252-sample test set (random split)",
        "Straightforward measure of overall correctness; reliable because our dataset is balanced (50/50)",
        "98.41% means the SVM correctly classified 248 out of 252 test samples",
        "Our SVM accuracy is 98.41% — it correctly classified 248 of 252 test audio samples")

    keyword_box(doc, "Precision",
        "Of all samples predicted as FAKE, what fraction are actually FAKE",
        "SVM Precision = 100.00% — every sample we called FAKE was genuinely FAKE",
        "High precision means fewer false alarms (falsely accusing real speech of being fake)",
        "The SVM produced zero false positives on the test set — it never labelled a real voice as fake",
        "SVM had 100% precision — it never incorrectly labelled a real voice as fake in our test set")

    keyword_box(doc, "Recall",
        "Of all actually FAKE samples, what fraction did we correctly identify",
        "SVM Recall = 96.83% — we detected 96.83% of all fake audio in the test set",
        "High recall means fewer missed deepfakes (falsely saying a fake voice is real)",
        "About 3.17% of actual FAKE samples were missed (classified as REAL) — these are false negatives",
        "Our SVM recall is 96.83% — we detected nearly all fake audio, missing only 3.17%")

    keyword_box(doc, "F1-Score",
        "Harmonic mean of Precision and Recall — a single number balancing both",
        "SVM F1 = 98.39% (random split); F1 = 96.65% (conversion-aware)",
        "More informative than accuracy alone; penalises either very low precision or very low recall",
        "F1 of 98.39% confirms the SVM is strong in both detecting fakes and avoiding false alarms",
        "F1-score of 98.39% shows our SVM is well-balanced — high precision AND high recall")

    keyword_box(doc, "ROC-AUC",
        "Area under the Receiver Operating Characteristic curve; measures discrimination ability at all thresholds",
        "SVM ROC-AUC = 99.27% (random), 99.31% (conversion-aware)",
        "A perfect classifier has AUC=1.0; random guessing has AUC=0.5",
        "99.27% means the SVM is an excellent discriminator between REAL and FAKE across all decision thresholds",
        "Our ROC-AUC of 99.27% shows the SVM strongly separates the REAL and FAKE classes")

    keyword_box(doc, "Confusion Matrix",
        "A 2×2 table showing True Positives, True Negatives, False Positives, False Negatives",
        "Generated for all three models in results/confusion_matrices/",
        "Lets us see exactly what types of errors the model makes",
        "Shows that SVM makes zero False Positives but a small number of False Negatives",
        "The confusion matrix shows our SVM has no false alarms — all errors are missed deepfakes, not false accusations")

    # ══════════════════════════════════════════════════════════════════════════
    # PART 8 — WHY THESE THREE MODELS
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 8, "Why These Three Models?")

    body(doc,
         "We trained three models on exactly the same data and evaluated them with the same metrics. "
         "This is standard practice — by comparing multiple approaches, we can justify our final choice "
         "with evidence rather than guessing.")

    section_heading(doc, "Logistic Regression — the linear baseline")
    body(doc,
         "Logistic Regression finds a flat hyperplane (a generalised straight line in N dimensions) "
         "that separates REAL from FAKE. "
         "It scored 85.71% accuracy. The fact that it performed significantly worse than SVM "
         "tells us an important thing: the REAL/FAKE boundary in our 36-dimensional feature space "
         "is not a straight line. The data requires a curved boundary.")

    section_heading(doc, "Random Forest — the ensemble baseline")
    body(doc,
         "Random Forest builds 200 decision trees, each trained on a random subset of data and features. "
         "The majority vote of 200 trees gives the final answer. It scored 96.43% accuracy — much better "
         "than Logistic Regression. This confirms that complex (non-linear) models work well on our features. "
         "Random Forest does not need feature scaling because decision tree splits are threshold-based, "
         "not distance-based.")

    section_heading(doc, "SVM (RBF) — the winner")
    body(doc,
         "The SVM with RBF kernel found the best decision boundary in the 36D space, achieving 98.41% accuracy "
         "and a perfect precision of 100.00%. The RBF kernel allows the boundary to be curved and complex, "
         "perfectly suited to the non-linear nature of the acoustic feature space. "
         "The StandardScaler is essential before SVM because SVM is distance-based.")

    section_heading(doc, "Head-to-head comparison")
    simple_table(doc,
        ["Model", "Accuracy", "Precision", "Recall", "F1", "ROC-AUC", "Scaling needed"],
        [
            ["Logistic Regression", "85.71%", "86.29%", "84.92%", "85.60%", "93.56%", "Yes"],
            ["Random Forest", "96.43%", "96.80%", "96.03%", "96.41%", "98.88%", "No"],
            ["SVM (RBF)  ★ Selected", "98.41%", "100.00%", "96.83%", "98.39%", "99.27%", "Yes"],
        ],
        caption="Table 8.1 — Model Comparison (Random 80/20 Split)")

    body(doc,
         "The SVM was selected because it achieved the highest score on every metric, "
         "including a perfect precision score. The Logistic Regression was retained as a baseline comparison "
         "to confirm that the problem requires a non-linear model.")

    # ══════════════════════════════════════════════════════════════════════════
    # PART 9 — WHY SVM + RBF
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 9, "Why SVM + RBF?")

    section_heading(doc, "What is SVM?")
    body(doc,
         "Imagine the 36 acoustic features as coordinates in a 36-dimensional space. "
         "Each audio sample is a point in this space. "
         "The SVM finds the single best boundary surface that separates REAL points from FAKE points "
         "with the maximum possible gap (called the margin). "
         "The samples closest to the boundary are called support vectors — these define the boundary.",
         bold_kw=["margin", "support vectors"])

    section_heading(doc, "Why RBF kernel?")
    body(doc,
         "If the REAL and FAKE points are not separable by a straight flat surface, "
         "the SVM needs a curved boundary. The RBF (Radial Basis Function) kernel "
         "mathematically projects the data into a higher-dimensional space where a flat boundary "
         "becomes a curved one in the original space. In practice, this means the SVM can "
         "create complex, non-linear decision boundaries. "
         "Since Logistic Regression (straight line) scored only 85.71%, the non-linear "
         "SVM + RBF is clearly needed.",
         bold_kw=["RBF (Radial Basis Function)", "non-linear decision boundaries"])

    flow_box(doc, [
        "36-dimensional acoustic feature vector",
        "RBF kernel maps to higher-dimensional space",
        "Optimal curved decision boundary found",
        "REAL  ←  boundary  →  FAKE",
        "Prediction + confidence from predict_proba()",
    ], title="How SVM+RBF classifies audio", width_inches=4.2)

    section_heading(doc, "Why StandardScaler before SVM?")
    body(doc,
         "The SVM measures distances between points using the feature values. "
         "If MFCC coefficient 1 has values around 200 while ZCR values are around 0.05, "
         "the SVM will almost ignore ZCR — the tiny ZCR differences are swamped by the huge MFCC scale. "
         "StandardScaler fixes this by making every feature have the same scale (mean=0, std=1).")

    section_heading(doc, "Why probability=True?")
    body(doc,
         "By default, SVM only tells you which class it predicts — REAL or FAKE. "
         "With probability=True, the SVM uses a technique called Platt scaling "
         "(fitting a logistic regression on the SVM's raw scores) to also produce probability estimates. "
         "These probabilities are used as our confidence score. "
         "This is why we can report '97.5% confident this is FAKE'.",
         bold_kw=["Platt scaling", "confidence score"])

    # ══════════════════════════════════════════════════════════════════════════
    # PART 10 — MODEL EVALUATION
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 10, "Model Evaluation Explained")

    body(doc, "Let us make every metric concrete using the REAL/FAKE scenario. "
         "In our 252-sample test set: 126 REAL and 126 FAKE samples.")

    section_heading(doc, "Accuracy")
    body(doc, "Out of 252 test samples, how many did we get right?")
    body(doc, "SVM: 248 correct out of 252 → 248 / 252 = 98.41%", bold_kw=["98.41%"])

    section_heading(doc, "Precision — of all predicted FAKE, how many were truly FAKE?")
    body(doc, "SVM: Every sample it called FAKE was actually FAKE → Precision = 100.00%")
    body(doc, "This means: 0 false alarms. The SVM never wrongly accused a real voice of being fake.", bold_kw=["0 false alarms"])

    section_heading(doc, "Recall — of all actual FAKE samples, how many did we catch?")
    body(doc, "SVM: It caught 96.83% of all fake samples. About 3.17% of actual fakes were missed (called REAL).")
    body(doc, "In 126 FAKE test samples, approximately 4 were misclassified as REAL.")

    section_heading(doc, "F1-Score — the balanced metric")
    body(doc,
         "F1 = 98.39% means both precision and recall are high. "
         "A high F1 means the model is strong at both detecting fakes AND avoiding false alarms.")

    section_heading(doc, "ROC-AUC — the threshold-independent metric")
    body(doc,
         "The ROC curve plots True Positive Rate vs False Positive Rate at every possible decision threshold. "
         "AUC of 99.27% means: if we randomly pick one FAKE and one REAL sample, the SVM will rank "
         "the FAKE sample as more 'fake-likely' than the REAL sample 99.27% of the time.")

    section_heading(doc, "The three numbers to keep clear")
    simple_table(doc,
        ["Number", "Meaning", "Test size", "What it tells us"],
        [
            ["98.41%", "Official random-split model accuracy", "252 samples", "How well the model classifies held-out audio"],
            ["96.59%", "Conversion-aware accuracy", "~252 samples with 11 held-out pairs", "Performance on unseen voice conversion types"],
            ["83.3%", "Deployment smoke test", "6 samples only", "End-to-end system integration check — NOT model accuracy"],
        ],
        caption="Table 10.1 — Three Different Numbers — Do NOT mix them up")

    callout(doc, "Critical:",
            "If a teacher asks 'what is your model accuracy?', the answer is 98.41% (random split) or 96.59% (conversion-aware). "
            "Never say 83.3% — that was just a 6-sample integration test.",
            bg='FFF3E0', label_color=ORANGE)

    # ══════════════════════════════════════════════════════════════════════════
    # PART 11 — CONVERSION-AWARE EVALUATION
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 11, "Conversion-Aware Evaluation")

    section_heading(doc, "The problem with ordinary random splitting")
    body(doc,
         "In a normal random train/test split, samples from the same voice conversion pair "
         "can end up in both the training set and the test set. "
         "For example, 'source speaker A converted to speaker B using system X' might have "
         "60 samples in training and 15 in the test set. "
         "The model may learn artifacts specific to that particular conversion system — "
         "not general 'deepfake patterns'. This gives an overly optimistic evaluation.")

    section_heading(doc, "What is a conversion pair?")
    body(doc,
         "Each FAKE sample has a source_stem identifier. Samples with the same source_stem "
         "were generated by the same voice conversion algorithm. "
         "Our dataset has multiple unique conversion pairs.")

    section_heading(doc, "What we did differently")
    body(doc,
         "We completely separated conversion pairs across training and testing. "
         "All samples from 11 voice conversion types went entirely into the test set — "
         "none of those conversion types appeared in training. "
         "The model had to generalise to voice conversion systems it had never seen during training.")

    add_figure(doc, f"{FIG}/06_conversion_aware_evaluation.png",
               "Figure 11.1 — Conversion-aware evaluation: 11 held-out conversion pairs", 5.5)

    section_heading(doc, "Results and what they mean")
    body(doc,
         "SVM accuracy dropped from 98.41% (random split) to 96.59% (conversion-aware). "
         "This small drop (1.82%) tells us: most of the model's performance comes from general acoustic patterns, "
         "not memorisation of specific conversion types. The model does generalise — "
         "but there is a small conversion-pair dependency.",
         bold_kw=["1.82%", "does generalise"])

    callout(doc, "Honest note:",
            "Even 96.59% is measured within the DeepVoice dataset distribution. "
            "The model cannot be guaranteed to perform this well on completely different AI voice generators "
            "or audio from very different recording conditions.",
            bg='FFF8E1', label_color=ORANGE)

    # ══════════════════════════════════════════════════════════════════════════
    # PART 12 — FLASK APPLICATION
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 12, "The Flask Application")

    section_heading(doc, "What Flask does in this project")
    body(doc,
         "Flask is the backbone of the web application. When you open the browser, Flask serves "
         "the HTML pages. When you upload a file, Flask receives it, processes it, runs the ML model, "
         "and sends back the result. Flask is defined in app.py.")

    section_heading(doc, "What happens at startup")
    body(doc, "When the Flask app starts (python app.py), it:")
    for item in [
        "Loads model_metadata.json to get the 36 feature names in the correct order",
        "Loads detector.pkl using joblib.load() — the trained SVM pipeline",
        "Creates the uploads/ directory if it does not exist",
        "Creates the SQLite database table if it does not exist (init_db())",
        "Starts listening for HTTP requests",
    ]:
        bullet(doc, item)
    body(doc, "The model is loaded once. Every request after that reuses the loaded model from memory. "
         "This is much faster than reloading it for every upload.")

    section_heading(doc, "The /analyze endpoint — core logic")
    flow_box(doc, [
        "POST /analyze — receive multipart upload",
        "Check 'audio' field exists in request",
        "Validate file extension (.wav .mp3 .ogg .flac)",
        "Save file to uploads/ with safe filename",
        "soundfile.info() → measure duration",
        "extract_features(filepath) → 36-number NumPy array",
        "pd.DataFrame([features], columns=feature_names)",
        "classifier.predict() → 0 (REAL) or 1 (FAKE)",
        "classifier.predict_proba() → confidence %",
        "save_result() → INSERT INTO detections (SQLite)",
        "os.remove(filepath) → delete temp file",
        "return jsonify(result, confidence, filename, duration)",
    ], title="POST /analyze — step by step", width_inches=4.5)

    section_heading(doc, "Error handling")
    body(doc,
         "If anything fails — bad file format, audio too short, decoding error, feature extraction error — "
         "the exception is caught, the temporary file is deleted (so nothing accumulates), "
         "and an error message is returned as JSON. The user sees a clear error message in the browser.")

    section_heading(doc, "All routes")
    simple_table(doc,
        ["Route", "Method", "What it does"],
        [
            ["GET  /",         "GET",  "Serves the landing page (index.html)"],
            ["GET  /dashboard","GET",  "Serves the detection interface (dashboard.html)"],
            ["GET  /about",    "GET",  "Serves the about page (about.html)"],
            ["GET  /history",  "GET",  "Fetches all detection records from SQLite → history.html"],
            ["POST /analyze",  "POST", "Core endpoint: receives audio → predicts → returns JSON"],
        ],
        caption="Table 12.1 — Flask Routes")

    # ══════════════════════════════════════════════════════════════════════════
    # PART 13 — DATABASE
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 13, "The Database")

    section_heading(doc, "Why SQLite?")
    body(doc,
         "This is a college demonstration project. We do not need a database server like MySQL or PostgreSQL. "
         "SQLite stores the entire database in a single file called detections.db. "
         "It requires zero configuration, works entirely within Python using the sqlite3 module, "
         "and is more than sufficient for storing detection history in a single-user demo application.")

    section_heading(doc, "What is stored?")
    simple_table(doc,
        ["Column", "Type", "Example"],
        [
            ["id",         "Auto-increment integer", "1, 2, 3, ..."],
            ["filename",   "Text",                   "recording.wav"],
            ["result",     "Text",                   "fake  or  real"],
            ["confidence", "Real number",            "97.83"],
            ["timestamp",  "Text",                   "2026-08-22 18:30:00"],
        ],
        caption="Table 13.1 — detections table schema")

    body(doc, "No audio is stored in the database. Only metadata about each prediction is kept. "
         "The actual audio file is deleted immediately after processing.")

    flow_box(doc, [
        "SVM predicts FAKE with 97.8% confidence",
        "save_result('recording.wav', 'fake', 97.8)",
        "INSERT INTO detections → detections.db",
        "User visits /history page",
        "SELECT * FROM detections ORDER BY timestamp DESC",
        "History page shows all past detections in a table",
    ], title="Database write and read flow", width_inches=4.5)

    # ══════════════════════════════════════════════════════════════════════════
    # PART 14 — REAL PROJECT FLOW EXAMPLE
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 14, "Real Project Flow — Complete Example")

    body(doc,
         "Let us trace a single audio file from upload to result, step by step, "
         "using an actual 5-second WAV file of a human voice.",
         bold_kw=["step by step"])

    steps_14 = [
        ("User uploads recording.wav (5 seconds)",
         "The browser sends a multipart HTTP POST request to http://localhost:5000/analyze. "
         "Flask receives the request and finds the file in request.files['audio']."),
        ("Flask validates the format",
         "The filename is recording.wav. Extension '.wav' is in the allowed list. "
         "werkzeug.utils.secure_filename('recording.wav') returns 'recording.wav' (safe). "
         "File is saved to uploads/recording.wav."),
        ("Duration is measured",
         "soundfile.info('uploads/recording.wav') returns duration=5.12 seconds. "
         "5.12 ≥ 0.5 — check passed. Processing continues."),
        ("Audio is loaded and preprocessed",
         "librosa.load('uploads/recording.wav', sr=None, mono=True) loads the audio. "
         "If original SR was 44,100 Hz, librosa.resample() resamples to 16,000 Hz. "
         "Result: audio array of shape (81,920,) for 5.12 seconds at 16 kHz."),
        ("36 acoustic features are extracted",
         "librosa.feature.mfcc → shape (13, 161 frames). np.mean → 13 values. np.std → 13 values. "
         "spectral_centroid, spectral_bandwidth, spectral_rolloff each → 2 values. "
         "zero_crossing_rate → 2 values. rms → 2 values. "
         "np.concatenate() combines all into features array of shape (36,)."),
        ("Feature vector is validated",
         "assert len(features) == 36 ✓.  assert np.isfinite(features).all() ✓. "
         "Feature extraction completed successfully."),
        ("DataFrame is created with column names",
         "pd.DataFrame([features], columns=['mfcc_mean_01', ..., 'rms_std']). "
         "Column names come from model_metadata.json. "
         "This ensures the StandardScaler maps the right scaling parameters to the right columns."),
        ("Pipeline runs: StandardScaler → SVM",
         "classifier.predict(features_df) internally: (1) StandardScaler transforms the 36 values, "
         "(2) scaled values go into SVC.predict(). "
         "Result: label = 1 → 'fake'."),
        ("Confidence is computed",
         "classifier.predict_proba(features_df) returns [[0.0217, 0.9783]]. "
         "Probability of class 1 (FAKE) = 0.9783 → confidence = 97.83%."),
        ("Result is saved to database",
         "save_result('recording.wav', 'fake', 97.83) runs "
         "INSERT INTO detections (filename, result, confidence, timestamp). "
         "New row appears in detections.db."),
        ("Temporary file is deleted",
         "os.remove('uploads/recording.wav') removes the file. "
         "No audio is permanently stored on the server."),
        ("JSON response is returned",
         '{"result": "fake", "confidence": 97.83, "filename": "recording.wav", "duration": 5.12}. '
         "Browser JavaScript reads this and displays 'FAKE — 97.83% confidence' to the user."),
    ]

    for i, (title, detail) in enumerate(steps_14, 1):
        sub_heading(doc, f"Step {i}: {title}")
        body(doc, detail)

    callout(doc, "End result:", "The user sees 'FAKE' with 97.83% confidence in the browser within a few seconds. "
            "The detection is logged to history. No audio is kept.",
            bg='E8F5E9', label_color=GREEN)

    # ══════════════════════════════════════════════════════════════════════════
    # PART 15 — RESULTS AND WHAT THEY MEAN
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 15, "Results and What They Actually Mean")

    section_heading(doc, "Full results table")
    add_figure(doc, f"{FIG}/eda_08_model_comparison_chart.png",
               "Figure 15.1 — Model performance comparison (random split vs conversion-aware)", 5.8)

    section_heading(doc, "What the high accuracy tells us")
    body(doc,
         "The SVM achieving 98.41% accuracy on 252 held-out samples means: "
         "the 36 acoustic features we extracted contain significant discriminative information "
         "that separates REAL from FAKE audio in the DeepVoice dataset. "
         "The features capture real acoustic differences between genuine and voice-converted speech.",
         bold_kw=["36 acoustic features", "discriminative information"])

    section_heading(doc, "What the results do NOT tell us")
    body(doc,
         "The model was trained and tested entirely within the DeepVoice dataset. "
         "You CANNOT say: 'Our system can detect any AI-generated voice'. "
         "You CAN say: 'Our system achieves 98.41% accuracy on the DeepVoice dataset, "
         "which contains voice-conversion-generated audio'. "
         "For a different deepfake generation system (e.g., a 2024 neural codec voice cloner), "
         "performance may differ — we simply do not know.")

    callout(doc, "What to say to the teacher:",
            "Our model achieves 98.41% accuracy on this dataset, which shows that classical ML with acoustic "
            "features is effective for voice conversion detection within this data distribution. "
            "We acknowledge that real-world generalisation beyond this dataset would require further evaluation.",
            bg='E8F5E9', label_color=GREEN)

    # ══════════════════════════════════════════════════════════════════════════
    # PART 16 — LIMITATIONS
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 16, "Limitations — Being Honest")

    body(doc, "Every project has limitations. Knowing and stating them shows maturity.")

    limits = [
        ("Dataset scope",
         "The model was trained and tested on 1,256 samples from one dataset (DeepVoice). "
         "Results cannot be directly extrapolated to all deepfake systems or all languages."),
        ("Voice conversion only",
         "The FAKE samples in DeepVoice are all voice-conversion-generated. "
         "Text-to-speech deepfakes may have different acoustic characteristics. "
         "The model has never seen TTS deepfakes."),
        ("Handcrafted features",
         "We compute statistical aggregates (mean, std) per clip. "
         "Temporal patterns within the clip are not captured. "
         "A recurrent neural network might extract additional information."),
        ("Minimum duration constraint",
         "Audio shorter than 0.5 seconds is rejected. Short command phrases cannot be analysed."),
        ("Confidence is not a guaranteed probability",
         "The confidence score comes from Platt-scaled SVM probabilities. "
         "It is the model's internal estimate of certainty, not a validated real-world probability."),
        ("Environmental noise and compression",
         "The model was not tested on noisy recordings or heavily compressed audio. "
         "Background noise or low-bitrate MP3 compression may affect features and reduce accuracy."),
        ("New deepfake generators",
         "AI voice generation technology evolves rapidly. "
         "A system trained on 2023 deepfakes may not work as well on 2025 systems."),
    ]

    for title, detail in limits:
        bullet(doc, detail, bold_prefix=title)

    # ══════════════════════════════════════════════════════════════════════════
    # PART 17 — VIVA Q&A
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 17, "What to Say to the Teacher")

    section_heading(doc, "30-second explanation")
    callout(doc, "",
            '"We built a web application that takes an audio file and tells you whether the voice is real or AI-generated. '
            'It extracts 36 acoustic measurements from the audio using a library called librosa, then feeds those measurements '
            'into a trained SVM model that classifies it as REAL or FAKE. The model achieved 98.41% accuracy on test data '
            'from the DeepVoice dataset. The application runs on Flask and uses SQLite to store history."',
            bg='E3F2FD', label_color=BLUE)

    section_heading(doc, "1-minute explanation")
    callout(doc, "",
            '"Our project is ScamShield, an AI scam defense and voice deepfake detection platform. Voice deepfakes are AI-generated audio that sounds like a real person. '
            'We use the DeepVoice dataset — a balanced set of 628 real and 628 fake audio samples. '
            'For each sample, we extract 36 acoustic features using librosa — these include MFCCs, spectral centroid, '
            'spectral bandwidth, spectral rolloff, zero crossing rate, and RMS energy. '
            'We compared three machine learning models: Logistic Regression, Random Forest, and SVM with an RBF kernel. '
            'SVM performed best with 98.41% accuracy. '
            'The final model is deployed as a Flask web app — users upload audio, get a REAL/FAKE prediction with a confidence score, '
            'and their results are stored in a SQLite database."',
            bg='E3F2FD', label_color=BLUE)

    section_heading(doc, "3-minute explanation")
    body(doc,
         "Start with the problem: AI voice synthesis makes it easy to generate convincing fake voices. "
         "Our goal was to automatically detect these fakes from acoustic features of the audio signal.")
    body(doc,
         "Dataset: We use the DeepVoice dataset from HuggingFace. "
         "The original dataset had 5,053 samples but was heavily imbalanced — 628 real vs 4,425 fake. "
         "We balanced it by randomly selecting 628 fake samples, giving us 1,256 balanced samples.")
    body(doc,
         "Feature engineering: Instead of using raw audio or deep learning, we handcraft 36 acoustic features. "
         "These include 26 MFCC features (13 means + 13 standard deviations) that capture spectral envelope shape, "
         "plus 10 features for spectral centroid, bandwidth, rolloff, zero crossing rate, and RMS energy. "
         "All features are mean and std aggregates across frames of the clip.")
    body(doc,
         "Model: We trained Logistic Regression, Random Forest, and SVM. "
         "SVM with RBF kernel won — 98.41% accuracy, 100% precision, 99.27% ROC-AUC. "
         "We also ran a conversion-aware evaluation where 11 voice conversion types were completely "
         "held out from training — SVM still achieved 96.59% accuracy.")
    body(doc,
         "Deployment: The trained SVM pipeline (StandardScaler + SVC) is saved as a 93 KB file using joblib. "
         "A Flask web app loads this file at startup and handles audio uploads through a REST API. "
         "Detection history is stored in SQLite. "
         "The smoke test confirmed end-to-end integration works correctly.")

    section_heading(doc, "Common teacher questions — with answers")
    body(doc, "Here are the most likely questions. Read each answer and practice saying it naturally.")

    qas = [
        ("What is the project?",
         "A web application that detects whether an audio recording contains a genuine or AI-generated voice, "
         "using a trained SVM model on 36 acoustic features."),

        ("Why did you choose this problem?",
         "Voice deepfakes are a growing threat to digital security, authentication systems, and information integrity. "
         "Detecting them automatically is a practical and relevant AI problem."),

        ("What is a voice deepfake?",
         "An audio recording that was generated or modified by AI to sound like a specific person's voice. "
         "Our dataset specifically uses voice conversion — transforming one speaker's voice to sound like another."),

        ("What dataset did you use?",
         "The DeepVoice dataset from HuggingFace (SpeechAntiSpoofingBenchmarks/DeepVoice). "
         "It contains genuine and voice-conversion-generated speech samples."),

        ("Why did you balance the dataset?",
         "The original dataset had 628 real and 4,425 fake samples — a 7:1 imbalance. "
         "Training on an imbalanced dataset causes the model to be biased toward predicting the majority class. "
         "We under-sampled the fake class to get exactly 628 of each, eliminating this bias."),

        ("What is feature extraction?",
         "The process of converting raw audio into a fixed set of numerical measurements "
         "that a machine learning model can work with. "
         "We compute 36 acoustic measurements from each audio clip."),

        ("Why 36 features?",
         "We chose 13 MFCC means, 13 MFCC standard deviations, and mean+std for 5 other acoustic characteristics. "
         "This gives 26 + 2 + 2 + 2 + 2 + 2 = 36. "
         "This combination captures spectral shape, brightness, energy distribution, and voicing dynamics."),

        ("What is MFCC?",
         "Mel-Frequency Cepstral Coefficients. They describe the shape of the audio's frequency spectrum "
         "in a way that mimics how human hearing works. "
         "13 MFCC values per frame capture the overall vocal tract characteristics."),

        ("Why MFCC?",
         "Voice conversion changes the spectral shape of speech. "
         "MFCCs directly represent this spectral shape, making them very sensitive to conversion artifacts."),

        ("What is spectral centroid?",
         "The weighted average frequency of the audio spectrum — essentially how 'bright' or 'dark' the sound is. "
         "Voice conversion may alter this characteristic."),

        ("What is zero crossing rate?",
         "How many times per second the audio waveform crosses the zero-amplitude line. "
         "It distinguishes voiced speech (low ZCR) from unvoiced speech (high ZCR). "
         "Voice conversion may alter voicing dynamics."),

        ("What is RMS energy?",
         "Root Mean Square energy — the average loudness of the audio frame by frame. "
         "Synthetic speech may have different energy envelopes compared to natural speech."),

        ("Why StandardScaler?",
         "SVM uses distances to make decisions. "
         "Our 36 features have very different numerical scales — some are hundreds, some are fractions. "
         "StandardScaler makes all features have mean=0 and std=1, so no single feature dominates."),

        ("Why SVM?",
         "SVM achieved the best performance: 98.41% accuracy, perfect 100% precision, 99.27% ROC-AUC. "
         "It outperformed both Logistic Regression (85.71%) and Random Forest (96.43%)."),

        ("Why RBF kernel?",
         "The acoustic feature space is not linearly separable — Logistic Regression (which uses a linear boundary) "
         "only achieved 85.71%. The RBF kernel allows the SVM to create curved, complex boundaries."),

        ("Why not just use Logistic Regression?",
         "It scored only 85.71% accuracy, significantly below SVM. "
         "This tells us the REAL/FAKE boundary in our 36D feature space is not a straight line."),

        ("Why not use Random Forest?",
         "Random Forest scored 96.43% — good, but SVM was better on every metric. "
         "We keep Random Forest in our comparison table to justify our choice with evidence."),

        ("What is accuracy?",
         "The percentage of all test samples classified correctly. "
         "SVM: 248 correct out of 252 test samples = 98.41%."),

        ("What is precision?",
         "Of all samples we labelled FAKE, what fraction were actually FAKE. "
         "SVM precision = 100.00% — zero false positives — we never called a real voice fake."),

        ("What is recall?",
         "Of all actually FAKE samples, what fraction did we correctly identify. "
         "SVM recall = 96.83% — we caught 96.83% of all fakes; about 3.17% were missed."),

        ("What is F1?",
         "The harmonic mean of precision and recall. "
         "SVM F1 = 98.39%. It is useful when you want a single balanced measure of both."),

        ("What is ROC-AUC?",
         "Area Under the Receiver Operating Characteristic curve. "
         "Measures the model's ability to distinguish REAL from FAKE at all possible decision thresholds. "
         "SVM ROC-AUC = 99.27%. Perfect = 1.0, random = 0.5."),

        ("What is conversion-aware evaluation?",
         "A stricter evaluation where we held out 11 entire voice conversion types from training. "
         "The test set only contained those unseen conversion types. "
         "SVM still achieved 96.59% — only 1.82% lower than the random split evaluation."),

        ("Why is 98.41% different from 96.59%?",
         "98.41% is from a standard random split — some samples from the same conversion type appear in both training and testing. "
         "96.59% is from conversion-aware evaluation — the 11 test conversion types were never seen in training. "
         "It is a harder, more honest evaluation of generalisation."),

        ("What is Flask?",
         "A lightweight Python web framework. "
         "It powers our web server — handles HTTP requests, serves HTML pages, processes uploads, and returns JSON."),

        ("What is the /analyze endpoint?",
         "A Flask route that receives audio file uploads via HTTP POST, runs the full ML pipeline, "
         "saves the result to SQLite, and returns the prediction as a JSON response."),

        ("Why SQLite?",
         "For a demonstration project, SQLite is more than sufficient. "
         "It is a file-based database with zero configuration, built into Python. "
         "We use it to store detection history so users can see past results."),

        ("How is the model saved?",
         "We use joblib.dump() to save the trained sklearn Pipeline to a file called detector.pkl. "
         "It is approximately 93 KB. At startup, Flask loads it with joblib.load() and keeps it in memory."),

        ("What happens if audio is shorter than 0.5 seconds?",
         "The feature extraction module detects the short duration and raises an error. "
         "Flask catches the error, deletes the temp file, and returns an error message to the user. "
         "Very short clips do not have enough frames for reliable statistical feature computation."),

        ("Can this detect every AI-generated voice?",
         "No. The model was trained on the DeepVoice dataset, which contains voice-conversion-generated fakes. "
         "For audio from different deepfake generators, different languages, or very different acoustic conditions, "
         "performance may differ. We cannot claim universal detection capability."),

        ("What are the limitations?",
         "Limited to 1,256 training samples from one dataset; only tested on voice-conversion deepfakes; "
         "handcrafted features do not capture temporal patterns; sensitive to noise and compression; "
         "confidence scores are not guaranteed real-world probabilities; new AI voice generators may behave differently."),

        ("What would you improve in future?",
         "Larger and more diverse dataset; additional acoustic features like delta-MFCCs; "
         "hyperparameter tuning using cross-validation; testing on audio from other deepfake systems; "
         "calibrating the confidence scores more rigorously."),

        ("What happens internally after upload?",
         "File saved → duration checked → audio loaded → resampled to 16 kHz → 36 features extracted → "
         "features scaled → SVM classifies → result saved to SQLite → temp file deleted → JSON returned to browser."),

        ("Why not use a neural network?",
         "Our classical ML approach with handcrafted features achieves 98.41% accuracy — "
         "excellent performance without GPU, large memory, or complex training pipelines. "
         "It is interpretable and deployable on any standard computer. "
         "A neural network would add complexity without a guaranteed improvement in this context."),

        ("What makes this project machine learning?",
         "We extracted labelled training examples (1,256 audio samples with REAL/FAKE labels), "
         "defined a feature representation, trained a model to learn the mapping from features to labels, "
         "and evaluated it on held-out test data — this is the complete supervised machine learning workflow."),
    ]

    for q, a in qas:
        teacher_box(doc, q, a)

    # ══════════════════════════════════════════════════════════════════════════
    # PART 18 — FINAL MENTAL MODEL
    # ══════════════════════════════════════════════════════════════════════════
    part_heading(doc, 18, "Final Mental Model — Remember This")

    flow_box(doc, [
        "AUDIO FILE (WAV / MP3 / OGG / FLAC)",
        "Flask validates format + duration ≥ 0.5s",
        "librosa extracts 36 ACOUSTIC FEATURES",
        "StandardScaler normalises all 36 values",
        "SVM (RBF kernel) classifies the vector",
        "REAL   or   FAKE",
        "Confidence score from predict_proba()",
        "SQLite logs filename, result, confidence, timestamp",
        "Browser shows result to user",
        "Temp audio file deleted",
    ], title="The Complete Mental Model", width_inches=4.5)

    section_heading(doc, "10 things to remember")
    ten = [
        "The project detects AI-generated voices using machine learning — not by listening, but by measuring.",
        "We extract 36 acoustic numbers from each audio clip: 26 MFCC + 10 spectral/energy features.",
        "The final model is SVM with RBF kernel, wrapped with StandardScaler in a scikit-learn Pipeline.",
        "The trained pipeline is saved in detector.pkl (~93 KB) and loaded once when Flask starts.",
        "Official accuracy: 98.41% (random split), 96.59% (conversion-aware). Never say 83.3% is the model accuracy.",
        "StandardScaler is critical before SVM because our features have very different numerical scales.",
        "The Flask /analyze endpoint receives audio, extracts features, runs SVM, stores in SQLite, and returns JSON.",
        "Conversion-aware evaluation is more rigorous: 11 voice conversion types were completely held out from training.",
        "The model was trained on the DeepVoice dataset only — it cannot be claimed to detect all AI voices universally.",
        "Audio files are never permanently stored — they are deleted immediately after prediction.",
    ]
    for i, item in enumerate(ten, 1):
        bullet(doc, item, bold_prefix=f"{i}.")

    # Final callout
    body(doc, "")
    callout(doc, "You are ready.",
            "If you understand these 10 points, the pipeline diagram, and the results table, "
            "you can answer any teacher question about this project confidently. Good luck!",
            bg='E8F5E9', label_color=GREEN)

    # ── SAVE ──────────────────────────────────────────────────────────────────
    os.makedirs("docs", exist_ok=True)
    out = "docs/Voice_Deepfake_Detector_Project_Understanding_Guide.docx"
    doc.save(out)
    size = os.path.getsize(out) / 1024
    print(f"\nSaved: {out}")
    print(f"Size:  {size:.1f} KB")
    return out


if __name__ == "__main__":
    build()
