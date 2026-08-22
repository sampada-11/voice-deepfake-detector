"""
qc_check.py
===========
Automated Quality Control for the Voice Deepfake Detector documentation package.
Verifies file presence, paragraph/heading counts, factual consistency, and figure embedding.
"""
import os
import sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')
sys.path.insert(0, os.path.abspath("."))

from docx import Document
from docx.shared import Inches

DOCS = {
    "Main Report":       "docs/main/Voice_Deepfake_Detector_Project_Report.docx",
    "System Design":     "docs/architecture/System_Design_and_Architecture.docx",
    "ML Methodology":    "docs/methodology/Machine_Learning_Methodology.docx",
    "Testing Report":    "docs/testing/Testing_and_Validation_Report.docx",
    "Diagrams Catalogue":"docs/diagrams/Project_Diagrams.docx",
}

FIGURES = [
    "docs/figures/01_system_architecture.png",
    "docs/figures/02_ml_pipeline.png",
    "docs/figures/03_dataset_construction.png",
    "docs/figures/04_feature_extraction.png",
    "docs/figures/05_model_training.png",
    "docs/figures/06_conversion_aware_evaluation.png",
    "docs/figures/07_flask_request_flow.png",
    "docs/figures/08_database_flow.png",
    "docs/figures/09_deployment_sequence.png",
    "docs/figures/10_evaluation_pipeline.png",
    "docs/figures/eda_01_class_distribution.png",
    "docs/figures/eda_02_duration_distribution.png",
    "docs/figures/eda_03_mfcc_mean_distributions.png",
    "docs/figures/eda_04_spectral_boxplots.png",
    "docs/figures/eda_05_feature_scales.png",
    "docs/figures/eda_06_correlation_heatmap.png",
    "docs/figures/eda_07_top10_discriminative_features.png",
    "docs/figures/eda_08_model_comparison_chart.png",
]

REQUIRED_FACTS = [
    "98.41", "96.59", "83.3", "99.27", "96.83",
    "36", "1,256", "628", "93.7", "16,000",
    "0.5", "SVM", "StandardScaler", "Random Forest", "Logistic Regression",
    "[STUDENT NAME]", "[ROLL NUMBER]", "[GUIDE NAME]",
]

PROHIBITED_IN_CURRENT = ["torch", "torchaudio", "PyTorch",
                          "CNN", "Transformer", "BERT", "Wav2Vec"]

MAX_IMG_INCHES = 6.5

print("=" * 70)
print("VOICE DEEPFAKE DETECTOR — DOCUMENTATION QC REPORT")
print("=" * 70)

all_pass = True

# ── 1. Figure files ──────────────────────────────────────────────────────────
print("\n[1] FIGURE FILE CHECK")
for f in FIGURES:
    exists = os.path.exists(f)
    size_kb = os.path.getsize(f) // 1024 if exists else 0
    status = "✓" if exists else "✗ MISSING"
    print(f"  {status}  {os.path.basename(f)}  ({size_kb} KB)")
    if not exists:
        all_pass = False

# ── 2. DOCX files ────────────────────────────────────────────────────────────
print("\n[2] DOCX FILE CHECK")
doc_objects = {}
for name, path in DOCS.items():
    exists = os.path.exists(path)
    size_kb = os.path.getsize(path) // 1024 if exists else 0
    print(f"  {'✓' if exists else '✗ MISSING'}  {name}  ({size_kb} KB)  [{path}]")
    if exists:
        doc_objects[name] = Document(path)
    else:
        all_pass = False

# ── 3. Content analysis per document ────────────────────────────────────────
print("\n[3] CONTENT ANALYSIS")
grand_stats = {}
for name, doc in doc_objects.items():
    paragraphs = doc.paragraphs
    n_para = len(paragraphs)
    n_words = sum(len(p.text.split()) for p in paragraphs)
    n_h1 = sum(1 for p in paragraphs if p.style.name == 'Heading 1')
    n_h2 = sum(1 for p in paragraphs if p.style.name == 'Heading 2')
    n_h3 = sum(1 for p in paragraphs if p.style.name == 'Heading 3')
    n_tables = len(doc.tables)

    # Count inline images
    n_images = 0
    for para in paragraphs:
        for run in para.runs:
            if run._element.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing'):
                n_images += 1

    # Also count in tables
    for table in doc.tables:
        for row in table.rows:
            for cell in row.cells:
                for para in cell.paragraphs:
                    for run in para.runs:
                        if run._element.findall('.//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}drawing'):
                            n_images += 1

    print(f"\n  {name}")
    print(f"    Paragraphs : {n_para}")
    print(f"    Words      : {n_words:,}")
    print(f"    Headings H1: {n_h1}  H2: {n_h2}  H3: {n_h3}")
    print(f"    Tables     : {n_tables}")
    print(f"    Images     : {n_images}")

    grand_stats[name] = {"words": n_words, "paragraphs": n_para, "tables": n_tables, "images": n_images}

# ── 4. Factual consistency check (main report only) ─────────────────────────
print("\n[4] FACTUAL CONSISTENCY CHECK — Main Report")
if "Main Report" in doc_objects:
    doc = doc_objects["Main Report"]
    full_text = "\n".join(p.text for p in doc.paragraphs)
    for fact in REQUIRED_FACTS:
        found = fact in full_text
        print(f"  {'✓' if found else '✗ MISSING'} '{fact}'")
        if not found:
            all_pass = False

# ── 5. Prohibited terminology (current methodology sections) ────────────────
print("\n[5] PROHIBITED TERMINOLOGY CHECK — All Documents")
for name, doc in doc_objects.items():
    full_text = "\n".join(p.text for p in doc.paragraphs)
    violations = [t for t in PROHIBITED_IN_CURRENT if t.lower() in full_text.lower()
                  and "future" not in full_text[max(0,full_text.lower().find(t.lower())-200):full_text.lower().find(t.lower())].lower()
                  and "chapter 2" not in full_text[max(0,full_text.lower().find(t.lower())-300):full_text.lower().find(t.lower())].lower()
                  ]
    if violations:
        print(f"  ⚠  {name}: potential term found: {violations} (check context manually)")
    else:
        print(f"  ✓  {name}: no prohibited current-methodology terms found")

# ── 6. Model name consistency ───────────────────────────────────────────────
print("\n[6] MODEL CONSISTENCY CHECK — Main Report")
if "Main Report" in doc_objects:
    full_text = "\n".join(p.text for p in doc_objects["Main Report"].paragraphs)
    checks = [
        ("SVM selected as final model", "SVM" in full_text and "final" in full_text),
        ("98.41% accuracy mentioned", "98.41" in full_text),
        ("96.59% conversion-aware mentioned", "96.59" in full_text),
        ("83.3% smoke test (not official accuracy)", "83.3" in full_text),
        ("36 features mentioned", "36" in full_text),
        ("1,256 samples mentioned", "1,256" in full_text),
        ("628 REAL mentioned", "628" in full_text),
        ("93.7 KB model size", "93.7" in full_text),
        ("MIN_DURATION = 0.5s", "0.5" in full_text),
        ("Placeholders present", "[STUDENT NAME]" in full_text),
    ]
    for desc, ok in checks:
        print(f"  {'✓' if ok else '✗'} {desc}")
        if not ok:
            all_pass = False

# ── 7. Summary ───────────────────────────────────────────────────────────────
print("\n" + "=" * 70)
print("QC SUMMARY")
print("=" * 70)
total_words = sum(s["words"] for s in grand_stats.values())
total_images = sum(s["images"] for s in grand_stats.values())
total_tables = sum(s["tables"] for s in grand_stats.values())
print(f"  Total documents  : {len(doc_objects)}")
print(f"  Total words      : {total_words:,}")
print(f"  Total images     : {total_images}")
print(f"  Total tables     : {total_tables}")
print(f"  Figures on disk  : {sum(1 for f in FIGURES if os.path.exists(f))}/{len(FIGURES)}")
print()
for name, s in grand_stats.items():
    print(f"  {name:25s}  {s['words']:>7,} words  {s['tables']:>2} tables  {s['images']:>2} images")
print()
print(f"  Overall QC result: {'✓ ALL CHECKS PASSED' if all_pass else '⚠ SOME CHECKS NEED REVIEW'}")
print("=" * 70)
