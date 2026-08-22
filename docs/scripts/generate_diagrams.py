"""
generate_diagrams.py
====================
Generates 10 professional matplotlib-based diagrams for the Voice Deepfake Detector project.
All diagrams are exported as high-resolution PNG files (200 DPI) into docs/figures/.
"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import numpy as np

FIGURES_DIR = "docs/figures"
os.makedirs(FIGURES_DIR, exist_ok=True)

# ─── Shared style constants ─────────────────────────────────────────────────
FONT_FAMILY = "DejaVu Sans"
BOX_BLUE   = "#2E6DA4"
BOX_GREEN  = "#2E8B57"
BOX_ORANGE = "#D2691E"
BOX_RED    = "#A62020"
BOX_GRAY   = "#5A5A5A"
BOX_PURPLE = "#6A3D9A"
BOX_TEAL   = "#1A7A7A"
ARROW_COLOR = "#333333"
BG_COLOR   = "white"
TEXT_WHITE  = "white"

def draw_box(ax, x, y, w, h, text, color=BOX_BLUE, fontsize=9, text_color="white", radius=0.04):
    """Draw a rounded rectangle with centered text."""
    box = FancyBboxPatch((x - w/2, y - h/2), w, h,
                          boxstyle=f"round,pad={radius}",
                          facecolor=color, edgecolor="white",
                          linewidth=1.5, zorder=3)
    ax.add_patch(box)
    ax.text(x, y, text, ha='center', va='center',
            fontsize=fontsize, color=text_color,
            fontweight='bold', fontfamily=FONT_FAMILY,
            zorder=4, wrap=False,
            multialignment='center')

def draw_arrow(ax, x1, y1, x2, y2, color=ARROW_COLOR):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=color,
                                lw=1.8, mutation_scale=14),
                zorder=2)

def save_fig(fig, name, dpi=200):
    path = os.path.join(FIGURES_DIR, name)
    fig.savefig(path, dpi=dpi, bbox_inches='tight',
                facecolor=BG_COLOR, edgecolor='none')
    plt.close(fig)
    print(f"  Saved: {path}")

# ─────────────────────────────────────────────────────────────────────────────
# DIAGRAM 1: System Architecture
# ─────────────────────────────────────────────────────────────────────────────
def diagram_system_architecture():
    fig, ax = plt.subplots(figsize=(8, 11))
    ax.set_xlim(0, 8); ax.set_ylim(0, 11)
    ax.axis('off')
    fig.patch.set_facecolor(BG_COLOR)
    ax.set_facecolor(BG_COLOR)

    ax.text(4, 10.5, "Voice Deepfake Detector\nSystem Architecture",
            ha='center', va='center', fontsize=13, fontweight='bold',
            fontfamily=FONT_FAMILY, color='#1a1a1a')

    steps = [
        (4, 9.6,  6.0, 0.6, "Browser / User Interface", BOX_TEAL),
        (4, 8.6,  6.0, 0.6, "Flask Web Application (app.py)", BOX_BLUE),
        (4, 7.6,  6.0, 0.6, "Audio Upload & File Validation\n(WAV / MP3 / OGG / FLAC ≤ 10 MB)", BOX_BLUE),
        (4, 6.55, 6.0, 0.6, "Duration Check (MIN = 0.5 s)\n+  Soundfile info()", BOX_BLUE),
        (4, 5.5,  6.0, 0.6, "Acoustic Feature Extraction\n(librosa / soundfile)", BOX_ORANGE),
        (4, 4.45, 6.0, 0.6, "36-Dimensional Feature Vector\n(MFCCs + Spectral + ZCR + RMS)", BOX_ORANGE),
        (4, 3.4,  6.0, 0.6, "StandardScaler  →  SVM (RBF kernel)\n[sklearn Pipeline – detector.pkl  93.7 KB]", BOX_GREEN),
        (4, 2.35, 6.0, 0.6, "Prediction: REAL / FAKE\n+ Confidence Score (predict_proba)", BOX_GREEN),
        (4, 1.3,  6.0, 0.6, "SQLite Logging  (detections.db)", BOX_GRAY),
        (4, 0.3,  6.0, 0.55,"JSON Response → Frontend Display", BOX_TEAL),
    ]

    for (x, y, w, h, txt, col) in steps:
        draw_box(ax, x, y, w, h, txt, color=col, fontsize=8.5)

    for i in range(len(steps) - 1):
        y_top = steps[i][1] - steps[i][3]/2
        y_bot = steps[i+1][1] + steps[i+1][3]/2
        draw_arrow(ax, 4, y_top, 4, y_bot)

    save_fig(fig, "01_system_architecture.png")


# ─────────────────────────────────────────────────────────────────────────────
# DIAGRAM 2: ML Pipeline
# ─────────────────────────────────────────────────────────────────────────────
def diagram_ml_pipeline():
    fig, ax = plt.subplots(figsize=(13, 5))
    ax.set_xlim(0, 13); ax.set_ylim(0, 5)
    ax.axis('off')
    fig.patch.set_facecolor(BG_COLOR)

    ax.text(6.5, 4.6, "Machine Learning Pipeline – Voice Deepfake Detector",
            ha='center', va='center', fontsize=12, fontweight='bold',
            fontfamily=FONT_FAMILY, color='#1a1a1a')

    boxes = [
        (0.85, 2.5, 1.4, 0.9, "DeepVoice\nDataset\n(HuggingFace)", BOX_TEAL),
        (2.5,  2.5, 1.4, 0.9, "Dataset\nInspection\n& Balancing", BOX_BLUE),
        (4.15, 2.5, 1.4, 0.9, "Audio\nDecoding\n& Resampling", BOX_BLUE),
        (5.8,  2.5, 1.4, 0.9, "Feature\nExtraction\n36 features", BOX_ORANGE),
        (7.45, 2.5, 1.4, 0.9, "EDA &\nValidation", BOX_ORANGE),
        (9.1,  2.5, 1.4, 0.9, "StandardScaler\n+ Model\nTraining", BOX_GREEN),
        (10.75,2.5, 1.4, 0.9, "Evaluation\n& Selection", BOX_GREEN),
        (12.4, 2.5, 1.4, 0.9, "Serialize\ndetector.pkl\n(joblib)", BOX_PURPLE),
    ]
    for (x,y,w,h,txt,col) in boxes:
        draw_box(ax, x, y, w, h, txt, color=col, fontsize=8)

    for i in range(len(boxes)-1):
        draw_arrow(ax, boxes[i][0]+boxes[i][2]/2, boxes[i][1],
                       boxes[i+1][0]-boxes[i+1][2]/2, boxes[i+1][1])

    # Sub-labels below
    sub = [
        (0.85, 1.7, "5,053 samples\nHF dataset"),
        (2.5,  1.7, "628 REAL\n628 FAKE"),
        (4.15, 1.7, "16 kHz mono\n≥0.5 s clips"),
        (5.8,  1.7, "librosa\nsoundfile"),
        (7.45, 1.7, "No NaN\nNo Inf"),
        (9.1,  1.7, "LR / SVM\nRandom Forest"),
        (10.75,1.7, "Acc / F1\nROC-AUC"),
        (12.4, 1.7, "93.7 KB\n.pkl file"),
    ]
    for (x,y,txt) in sub:
        ax.text(x, y, txt, ha='center', va='center', fontsize=7.5,
                color='#444444', fontfamily=FONT_FAMILY, multialignment='center')

    save_fig(fig, "02_ml_pipeline.png")


# ─────────────────────────────────────────────────────────────────────────────
# DIAGRAM 3: Dataset Construction
# ─────────────────────────────────────────────────────────────────────────────
def diagram_dataset_construction():
    fig, ax = plt.subplots(figsize=(7, 10))
    ax.set_xlim(0, 7); ax.set_ylim(0, 10)
    ax.axis('off')
    fig.patch.set_facecolor(BG_COLOR)

    ax.text(3.5, 9.6, "Dataset Construction Flow", ha='center', va='center',
            fontsize=13, fontweight='bold', fontfamily=FONT_FAMILY)

    steps = [
        (3.5, 8.8, 5.5, 0.7, "DeepVoice Dataset (HuggingFace)\nSpeechAntiSpoofingBenchmarks/DeepVoice", BOX_TEAL),
        (3.5, 7.6, 5.5, 0.7, "Dataset Inspection\n5,053 Total Samples", BOX_BLUE),
    ]
    # Split
    draw_box(ax, 1.5, 6.35, 2.4, 0.65, "REAL (Bonafide)\n628 samples", BOX_GREEN, fontsize=8.5)
    draw_box(ax, 5.0, 6.35, 2.4, 0.65, "FAKE (Spoofed)\n4,425 samples", BOX_RED, fontsize=8.5)

    # Imbalance note
    draw_box(ax, 3.5, 5.15, 5.5, 0.65, "Class Imbalance Detected\nFAKE : REAL ≈ 7 : 1  →  Balancing Required", BOX_ORANGE, fontsize=8.5)

    # Balancing
    draw_box(ax, 3.5, 3.95, 5.5, 0.7,
             "Random Under-Sampling of FAKE\nSelect 628 FAKE samples  (random_seed = 42)", BOX_BLUE, fontsize=8.5)

    # Result split
    draw_box(ax, 1.5, 2.75, 2.4, 0.65, "628 REAL", BOX_GREEN, fontsize=9)
    draw_box(ax, 5.0, 2.75, 2.4, 0.65, "628 FAKE", BOX_RED, fontsize=9)

    draw_box(ax, 3.5, 1.6, 5.5, 0.7,
             "Balanced Modeling Dataset\n1,256 Samples   (628 REAL + 628 FAKE)", BOX_GREEN, fontsize=9)

    draw_box(ax, 3.5, 0.5, 5.5, 0.7,
             "Feature Extraction  →  features.csv\n(1,256 rows × 40 columns)", BOX_PURPLE, fontsize=8.5)

    for (x,y,w,h,txt,col) in steps:
        draw_box(ax, x, y, w, h, txt, color=col, fontsize=8.5)

    # Arrows
    draw_arrow(ax, 3.5, 8.45, 3.5, 7.95)
    draw_arrow(ax, 3.5, 7.25, 1.5, 6.68)
    draw_arrow(ax, 3.5, 7.25, 5.0, 6.68)
    draw_arrow(ax, 1.5, 6.02, 2.5, 5.48)
    draw_arrow(ax, 5.0, 6.02, 4.5, 5.48)
    draw_arrow(ax, 3.5, 4.82, 3.5, 4.30)
    draw_arrow(ax, 3.5, 3.60, 1.5, 3.08)
    draw_arrow(ax, 3.5, 3.60, 5.0, 3.08)
    draw_arrow(ax, 1.5, 2.42, 2.5, 1.95)
    draw_arrow(ax, 5.0, 2.42, 4.5, 1.95)
    draw_arrow(ax, 3.5, 1.25, 3.5, 0.85)

    save_fig(fig, "03_dataset_construction.png")


# ─────────────────────────────────────────────────────────────────────────────
# DIAGRAM 4: Feature Extraction Pipeline
# ─────────────────────────────────────────────────────────────────────────────
def diagram_feature_extraction():
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_xlim(0, 12); ax.set_ylim(0, 7)
    ax.axis('off')
    fig.patch.set_facecolor(BG_COLOR)

    ax.text(6, 6.6, "Acoustic Feature Extraction Pipeline (36 Features)",
            ha='center', va='center', fontsize=12, fontweight='bold', fontfamily=FONT_FAMILY)

    # Input
    draw_box(ax, 1.1, 5.1, 1.8, 0.8, "Audio File\n(WAV/MP3/OGG\n/FLAC)", BOX_TEAL, fontsize=8)
    draw_arrow(ax, 2.0, 5.1, 2.8, 5.1)

    # Load
    draw_box(ax, 3.5, 5.1, 1.8, 0.8, "librosa.load()\nsr=None\nmono=True", BOX_BLUE, fontsize=8)
    draw_arrow(ax, 4.4, 5.1, 5.2, 5.1)

    # Resample
    draw_box(ax, 6.0, 5.1, 1.8, 0.8, "Resample to\n16,000 Hz\nif needed", BOX_BLUE, fontsize=8)
    draw_arrow(ax, 6.9, 5.1, 7.7, 5.1)

    # Duration check
    draw_box(ax, 8.5, 5.1, 1.8, 0.8, "Duration\nCheck\n≥ 0.5 sec", BOX_ORANGE, fontsize=8)
    draw_arrow(ax, 9.4, 5.1, 10.2, 5.1)

    # Reject
    draw_box(ax, 11.1, 5.1, 1.6, 0.8, "REJECT\n(ValueError)", BOX_RED, fontsize=8)
    ax.text(10.7, 5.5, "short", ha='center', fontsize=7.5, color=BOX_RED)

    # Feature extractors
    feat_boxes = [
        (1.2,  3.2, 1.8, 0.8, "MFCC\nN_FFT=2048\nHOP=512\n13 coeff", BOX_ORANGE),
        (3.15, 3.2, 1.8, 0.8, "Spectral\nCentroid\nWeighted\nmean freq", BOX_ORANGE),
        (5.1,  3.2, 1.8, 0.8, "Spectral\nBandwidth\nFreq spread\naround centroid", BOX_ORANGE),
        (7.05, 3.2, 1.8, 0.8, "Spectral\nRolloff\n85% energy\nthreshold", BOX_ORANGE),
        (9.0,  3.2, 1.8, 0.8, "Zero\nCrossing\nRate\nsign changes", BOX_ORANGE),
        (10.95,3.2, 1.8, 0.8, "RMS\nEnergy\nper-frame\namplitude", BOX_ORANGE),
    ]
    for (x,y,w,h,txt,col) in feat_boxes:
        draw_box(ax, x, y, w, h, txt, color=col, fontsize=7.5)
        draw_arrow(ax, 6.0, 4.7, x, y+0.4)

    # Aggregation
    draw_box(ax, 6.1, 1.85, 9.5, 0.75,
             "Statistical Aggregation:  mean() + std()  per feature group across time frames", BOX_PURPLE, fontsize=8.5)
    for (x,y,w,h,txt,col) in feat_boxes:
        draw_arrow(ax, x, y-0.4, 6.1, 2.22)

    # Feature counts
    count_labels = ["13 mean\n13 std\n= 26 feats", "1 mean\n1 std\n= 2", "1 mean\n1 std\n= 2",
                    "1 mean\n1 std\n= 2", "1 mean\n1 std\n= 2", "1 mean\n1 std\n= 2"]
    for i, (x,y,w,h,txt,col) in enumerate(feat_boxes):
        ax.text(x, y - 0.65, count_labels[i], ha='center', fontsize=7,
                color='#444', fontfamily=FONT_FAMILY, multialignment='center')

    # Final vector
    draw_box(ax, 6.1, 0.8, 9.5, 0.7,
             "36-Dimensional Feature Vector  →  Passed to StandardScaler + SVM Pipeline", BOX_GREEN, fontsize=9)
    draw_arrow(ax, 6.1, 1.47, 6.1, 1.15)

    save_fig(fig, "04_feature_extraction.png")


# ─────────────────────────────────────────────────────────────────────────────
# DIAGRAM 5: Model Training & Comparison
# ─────────────────────────────────────────────────────────────────────────────
def diagram_model_training():
    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_xlim(0, 10); ax.set_ylim(0, 8)
    ax.axis('off')
    fig.patch.set_facecolor(BG_COLOR)

    ax.text(5, 7.65, "Model Training and Comparison Architecture",
            ha='center', va='center', fontsize=12, fontweight='bold', fontfamily=FONT_FAMILY)

    # Input
    draw_box(ax, 5, 7.05, 7, 0.65, "features.csv  (1,256 × 36 features)  |  label column", BOX_TEAL, fontsize=9)
    draw_arrow(ax, 5, 6.72, 5, 6.40)
    draw_box(ax, 5, 6.1, 7, 0.55, "Stratified 80/20 Train-Test Split  (random_state=42)", BOX_BLUE, fontsize=9)
    draw_arrow(ax, 3.5, 5.82, 2.0, 5.50)
    draw_arrow(ax, 5.0, 5.82, 5.0, 5.50)
    draw_arrow(ax, 6.5, 5.82, 8.0, 5.50)

    # 3 models
    draw_box(ax, 2.0, 4.95, 3.2, 0.80,
             "Logistic Regression\nmax_iter=1000\nStandardScaler inside Pipeline", BOX_GRAY, fontsize=8)
    draw_box(ax, 5.0, 4.95, 3.2, 0.80,
             "SVM (RBF kernel)\nprobability=True\nStandardScaler inside Pipeline", BOX_GREEN, fontsize=8)
    draw_box(ax, 8.0, 4.95, 3.2, 0.80,
             "Random Forest\nn_estimators=200\n(no scaling needed)", BOX_BLUE, fontsize=8)

    # Evaluation
    draw_arrow(ax, 2.0, 4.55, 3.5, 3.90)
    draw_arrow(ax, 5.0, 4.55, 5.0, 3.90)
    draw_arrow(ax, 8.0, 4.55, 6.5, 3.90)
    draw_box(ax, 5.0, 3.55, 7, 0.65,
             "Evaluation: Accuracy  |  Precision  |  Recall  |  F1  |  ROC-AUC", BOX_ORANGE, fontsize=9)
    draw_arrow(ax, 5.0, 3.22, 5.0, 2.90)
    draw_box(ax, 5.0, 2.60, 7, 0.55,
             "ROC Curves  +  Confusion Matrices  +  Model Comparison Table", BOX_ORANGE, fontsize=9)
    draw_arrow(ax, 5.0, 2.32, 5.0, 2.00)
    draw_box(ax, 5.0, 1.70, 7, 0.55,
             "SVM (RBF) selected as Best Model  (Accuracy 98.41%, ROC-AUC 99.27%)", BOX_GREEN, fontsize=9)
    draw_arrow(ax, 5.0, 1.42, 5.0, 1.10)
    draw_box(ax, 5.0, 0.80, 7, 0.55,
             "Final Pipeline: StandardScaler + SVC  →  joblib.dump()  →  detector.pkl", BOX_PURPLE, fontsize=9)

    save_fig(fig, "05_model_training.png")


# ─────────────────────────────────────────────────────────────────────────────
# DIAGRAM 6: Conversion-Aware Evaluation
# ─────────────────────────────────────────────────────────────────────────────
def diagram_conversion_aware():
    fig, ax = plt.subplots(figsize=(10, 9))
    ax.set_xlim(0, 10); ax.set_ylim(0, 9)
    ax.axis('off')
    fig.patch.set_facecolor(BG_COLOR)

    ax.text(5, 8.65, "Conversion-Aware Evaluation Strategy",
            ha='center', va='center', fontsize=13, fontweight='bold', fontfamily=FONT_FAMILY)

    draw_box(ax, 5, 7.95, 8, 0.75,
             "features.csv  →  Separate REAL and FAKE sample pools", BOX_TEAL, fontsize=9.5)
    draw_arrow(ax, 5, 7.57, 5, 7.20)
    draw_box(ax, 5, 6.85, 8, 0.65,
             "Identify Unique Conversion Pairs via source_stem column\n(FAKE samples grouped by voice conversion type)", BOX_BLUE, fontsize=8.5)
    draw_arrow(ax, 5, 6.52, 5, 6.15)
    draw_box(ax, 5, 5.80, 8, 0.65,
             "Split Conversion Pairs  (80% Train / 20% Test)\nStrict non-overlap:  42 training pairs  |  11 held-out pairs", BOX_ORANGE, fontsize=8.5)

    # Branch
    draw_arrow(ax, 2.8, 5.48, 2.0, 4.90)
    draw_arrow(ax, 7.2, 5.48, 8.0, 4.90)

    draw_box(ax, 2.0, 4.55, 3.5, 0.65,
             "TRAINING SET\n42 conversion pairs\n(FAKE) + 80% REAL", BOX_GREEN, fontsize=8.5)
    draw_box(ax, 8.0, 4.55, 3.5, 0.65,
             "TEST SET\n11 held-out pairs\n(FAKE) + 20% REAL", BOX_RED, fontsize=8.5)

    ax.annotate("", xy=(5.0, 3.55), xytext=(2.0, 4.22),
                arrowprops=dict(arrowstyle="-|>", color=ARROW_COLOR, lw=1.8))
    ax.annotate("", xy=(5.0, 3.55), xytext=(8.0, 4.22),
                arrowprops=dict(arrowstyle="-|>", color=ARROW_COLOR, lw=1.8))

    # Validation box
    ax.text(5, 4.05, "ZERO OVERLAP VERIFIED\n(intersection = ∅)", ha='center', va='center',
            fontsize=8, color=BOX_RED, fontweight='bold', fontfamily=FONT_FAMILY)

    draw_box(ax, 5, 3.20, 8, 0.65,
             "Train Models on Training Set  (LR / SVM / Random Forest)", BOX_BLUE, fontsize=9)
    draw_arrow(ax, 5, 2.87, 5, 2.52)
    draw_box(ax, 5, 2.17, 8, 0.65,
             "Evaluate Exclusively on 11 Held-Out Conversion Pairs", BOX_ORANGE, fontsize=9)
    draw_arrow(ax, 5, 1.84, 5, 1.49)
    draw_box(ax, 5, 1.14, 8, 0.65,
             "Results:  SVM Acc=96.59%  |  F1=96.65%  |  ROC-AUC=99.31%", BOX_GREEN, fontsize=9)
    draw_arrow(ax, 5, 0.81, 5, 0.46)
    draw_box(ax, 5, 0.20, 8, 0.35,
             "Generalization within DeepVoice Dataset Confirmed", BOX_PURPLE, fontsize=9)

    save_fig(fig, "06_conversion_aware_evaluation.png")


# ─────────────────────────────────────────────────────────────────────────────
# DIAGRAM 7: Flask Request Flow
# ─────────────────────────────────────────────────────────────────────────────
def diagram_flask_request():
    fig, ax = plt.subplots(figsize=(7, 14))
    ax.set_xlim(0, 7); ax.set_ylim(0, 14)
    ax.axis('off')
    fig.patch.set_facecolor(BG_COLOR)

    ax.text(3.5, 13.65, "Flask Request Flow — POST /analyze",
            ha='center', va='center', fontsize=12, fontweight='bold', fontfamily=FONT_FAMILY)

    steps = [
        (3.5, 12.9, 5.5, 0.6, "User Selects Audio File in Browser", BOX_TEAL),
        (3.5, 12.0, 5.5, 0.6, "POST /analyze  (multipart form-data)", BOX_BLUE),
        (3.5, 11.1, 5.5, 0.6, "Check 'audio' field present in request.files", BOX_BLUE),
        (3.5, 10.2, 5.5, 0.6, "Validate file extension\n(WAV | MP3 | OGG | FLAC)", BOX_BLUE),
        (3.5,  9.3, 5.5, 0.6, "secure_filename() + Save to uploads/", BOX_BLUE),
        (3.5,  8.4, 5.5, 0.6, "sf.info(filepath)  →  measure audio duration", BOX_ORANGE),
        (3.5,  7.5, 5.5, 0.6, "extract_features(filepath)\n→  36-dim numpy array", BOX_ORANGE),
        (3.5,  6.6, 5.5, 0.6, "Validate: shape == (36,)\nNo NaN / No Inf", BOX_ORANGE),
        (3.5,  5.7, 5.5, 0.6, "pd.DataFrame([features], columns=feature_names)\n(feature order from model_metadata.json)", BOX_ORANGE),
        (3.5,  4.8, 5.5, 0.6, "classifier.predict(df)  +  predict_proba(df)", BOX_GREEN),
        (3.5,  3.9, 5.5, 0.6, "Map prediction  →  'real'  or  'fake'\nConfidence = probability × 100", BOX_GREEN),
        (3.5,  3.0, 5.5, 0.6, "save_result()  →  INSERT INTO detections\n(filename, result, confidence, timestamp)", BOX_GRAY),
        (3.5,  2.1, 5.5, 0.6, "os.remove(filepath)  — delete temp upload", BOX_GRAY),
        (3.5,  1.2, 5.5, 0.6, "return jsonify(result, confidence, filename, duration)", BOX_TEAL),
        (3.5,  0.35,5.5, 0.5, "Frontend renders REAL / FAKE verdict + confidence bar", BOX_TEAL),
    ]

    for (x,y,w,h,txt,col) in steps:
        draw_box(ax, x, y, w, h, txt, color=col, fontsize=8)

    for i in range(len(steps)-1):
        y1 = steps[i][1] - steps[i][3]/2
        y2 = steps[i+1][1] + steps[i+1][3]/2
        draw_arrow(ax, 3.5, y1, 3.5, y2)

    # Error path
    draw_box(ax, 6.3, 9.3,  1.1, 0.5, "400 Error", BOX_RED, fontsize=7.5)
    ax.annotate("", xy=(6.3, 9.3), xytext=(5.75, 9.3),
                arrowprops=dict(arrowstyle="-|>", color=BOX_RED, lw=1.4))
    ax.text(6.04, 9.52, "invalid", ha='center', fontsize=7, color=BOX_RED)

    save_fig(fig, "07_flask_request_flow.png")


# ─────────────────────────────────────────────────────────────────────────────
# DIAGRAM 8: Database Flow
# ─────────────────────────────────────────────────────────────────────────────
def diagram_database_flow():
    fig, ax = plt.subplots(figsize=(8, 7))
    ax.set_xlim(0, 8); ax.set_ylim(0, 7)
    ax.axis('off')
    fig.patch.set_facecolor(BG_COLOR)

    ax.text(4, 6.65, "Database Flow — SQLite Detection History",
            ha='center', va='center', fontsize=12, fontweight='bold', fontfamily=FONT_FAMILY)

    # Write path
    draw_box(ax, 2.0, 5.8, 3.2, 0.65, "Successful Prediction\n(result, confidence, filename)", BOX_GREEN, fontsize=9)
    draw_arrow(ax, 2.0, 5.47, 2.0, 5.0)
    draw_box(ax, 2.0, 4.65, 3.2, 0.65,
             "save_result(filename, result, confidence)\nINSERT INTO detections …", BOX_BLUE, fontsize=8.5)
    draw_arrow(ax, 2.0, 4.32, 2.0, 3.85)
    draw_box(ax, 2.0, 3.5, 3.2, 0.65, "detections.db  (SQLite file)\n[id, filename, result, confidence, timestamp]", BOX_GRAY, fontsize=8.5)

    # Schema
    ax.text(5.6, 5.8, "Table Schema:", ha='left', va='center', fontsize=9,
            fontweight='bold', fontfamily=FONT_FAMILY, color='#222')
    schema = [
        "id         INTEGER  PRIMARY KEY AUTOINCREMENT",
        "filename   TEXT     NOT NULL",
        "result     TEXT     NOT NULL  (real | fake)",
        "confidence REAL     NOT NULL  (0–100 %)",
        "timestamp  TEXT     NOT NULL  (YYYY-MM-DD HH:MM:SS)",
    ]
    for i, line in enumerate(schema):
        ax.text(5.6, 5.35 - i*0.32, line, ha='left', va='center', fontsize=7.5,
                fontfamily='DejaVu Sans Mono', color='#333')

    # Read path
    draw_arrow(ax, 2.0, 3.17, 2.0, 2.70)
    draw_box(ax, 2.0, 2.35, 3.2, 0.65,
             "GET /history\nSELECT * FROM detections\nORDER BY timestamp DESC", BOX_ORANGE, fontsize=8.5)
    draw_arrow(ax, 2.0, 2.02, 2.0, 1.55)
    draw_box(ax, 2.0, 1.20, 3.2, 0.65,
             "history.html\nRenders Detection Log Table", BOX_TEAL, fontsize=8.5)

    # Init
    draw_box(ax, 6.0, 2.35, 3.5, 0.65,
             "init_db()  (on startup)\nCREATE TABLE IF NOT EXISTS detections\n(runs once when Flask starts)", BOX_PURPLE, fontsize=8)
    ax.annotate("", xy=(3.6, 3.5), xytext=(4.25, 2.68),
                arrowprops=dict(arrowstyle="-|>", color="#888", lw=1.4,
                                linestyle='dashed'))
    ax.text(4.1, 3.1, "creates\nif missing", ha='center', fontsize=7.5, color='#666')

    save_fig(fig, "08_database_flow.png")


# ─────────────────────────────────────────────────────────────────────────────
# DIAGRAM 9: Deployment Sequence
# ─────────────────────────────────────────────────────────────────────────────
def diagram_deployment_sequence():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 12); ax.set_ylim(0, 8)
    ax.axis('off')
    fig.patch.set_facecolor(BG_COLOR)

    ax.text(6, 7.7, "Deployment Sequence Diagram", ha='center', va='center',
            fontsize=12, fontweight='bold', fontfamily=FONT_FAMILY)

    actors = [
        (1.2,  "User\n/ Browser",   BOX_TEAL),
        (3.6,  "Flask\nBackend",    BOX_BLUE),
        (6.0,  "Feature\nExtractor",BOX_ORANGE),
        (8.4,  "SVM\nModel",        BOX_GREEN),
        (10.8, "SQLite\nDatabase",  BOX_GRAY),
    ]
    # Draw actor boxes and lifelines
    for (x, lbl, col) in actors:
        draw_box(ax, x, 7.1, 1.8, 0.7, lbl, color=col, fontsize=8.5)
        ax.plot([x, x], [6.75, 0.3], color='#AAAAAA', lw=1, linestyle='--', zorder=1)

    # Messages
    msgs = [
        (1.2, 3.6, 6.5, "POST /analyze  (audio file)"),
        (3.6, 6.0, 5.9, "extract_features(filepath)"),
        (6.0, 3.6, 5.3, "36-dim feature vector"),
        (3.6, 8.4, 4.7, "classifier.predict(df)\nclassifier.predict_proba(df)"),
        (8.4, 3.6, 3.9, "label=0/1, probabilities"),
        (3.6,10.8, 3.2, "INSERT INTO detections\n(result, confidence, timestamp)"),
        (10.8,3.6, 2.5, "OK"),
        (3.6, 1.2, 1.7, "JSON: {result, confidence,\nfilename, duration}"),
    ]
    for (x_from, x_to, y, label) in msgs:
        ax.annotate("", xy=(x_to, y), xytext=(x_from, y),
                    arrowprops=dict(arrowstyle="-|>", color=ARROW_COLOR, lw=1.6))
        mid_x = (x_from + x_to) / 2
        ax.text(mid_x, y + 0.12, label, ha='center', va='bottom',
                fontsize=7.5, fontfamily=FONT_FAMILY, color='#222',
                multialignment='center')

    # Activation boxes
    for (x, lbl, col) in actors[1:4]:
        ax.add_patch(FancyBboxPatch((x - 0.12, 1.2), 0.24, 5.4,
                                    boxstyle="square,pad=0",
                                    facecolor=col, alpha=0.12, edgecolor='none', zorder=1))

    save_fig(fig, "09_deployment_sequence.png")


# ─────────────────────────────────────────────────────────────────────────────
# DIAGRAM 10: Model Evaluation Pipeline
# ─────────────────────────────────────────────────────────────────────────────
def diagram_evaluation_pipeline():
    fig, ax = plt.subplots(figsize=(9, 8))
    ax.set_xlim(0, 9); ax.set_ylim(0, 8)
    ax.axis('off')
    fig.patch.set_facecolor(BG_COLOR)

    ax.text(4.5, 7.7, "Model Evaluation Pipeline",
            ha='center', va='center', fontsize=12, fontweight='bold', fontfamily=FONT_FAMILY)

    steps = [
        (4.5, 7.05, 7.5, 0.65, "Held-Out Test Set  (252 samples — 20% of 1,256)", BOX_TEAL),
        (4.5, 6.15, 7.5, 0.65, "Trained Model Pipeline  (StandardScaler + SVC)", BOX_BLUE),
        (4.5, 5.25, 7.5, 0.65, "model.predict(X_test)  →  predicted labels\nmodel.predict_proba(X_test)  →  probability scores", BOX_BLUE),
    ]
    for (x,y,w,h,txt,col) in steps:
        draw_box(ax, x, y, w, h, txt, color=col, fontsize=9)
    for i in range(len(steps)-1):
        draw_arrow(ax, steps[i][0], steps[i][1]-steps[i][3]/2,
                       steps[i+1][0], steps[i+1][1]+steps[i+1][3]/2)

    draw_arrow(ax, 4.5, 4.92, 4.5, 4.57)

    # Metrics spread
    metric_boxes = [
        (1.2, 3.75, 1.8, 1.0, "Confusion\nMatrix\nTP/FP/TN/FN", BOX_ORANGE),
        (3.0, 3.75, 1.8, 1.0, "Accuracy\nPrecision\nRecall / F1", BOX_ORANGE),
        (4.8, 3.75, 1.8, 1.0, "ROC Curve\n& AUC\n(FAKE class)", BOX_ORANGE),
        (6.6, 3.75, 1.8, 1.0, "Classification\nReport\n(per-class)", BOX_ORANGE),
        (8.4, 3.75, 1.8, 1.0, "Train &\nTest\nTime (s)", BOX_GRAY),
    ]
    for (x,y,w,h,txt,col) in metric_boxes:
        draw_box(ax, x, y, w, h, txt, color=col, fontsize=8)
        draw_arrow(ax, 4.5, 4.57, x, y + 0.5)

    # Consolidate
    draw_box(ax, 4.5, 2.30, 7.5, 0.65,
             "model_comparison.csv  +  ROC plots  +  Confusion matrix PNGs", BOX_PURPLE, fontsize=9)
    for (x,y,w,h,txt,col) in metric_boxes:
        draw_arrow(ax, x, y-0.5, 4.5, 2.63)

    draw_arrow(ax, 4.5, 1.97, 4.5, 1.62)
    draw_box(ax, 4.5, 1.30, 7.5, 0.65,
             "Model Selection  →  SVM (RBF) selected as Final Model", BOX_GREEN, fontsize=9)
    draw_arrow(ax, 4.5, 0.97, 4.5, 0.62)
    draw_box(ax, 4.5, 0.30, 7.5, 0.55,
             "Serialization  →  joblib.dump(pipeline, 'models/detector.pkl')", BOX_GREEN, fontsize=9)

    save_fig(fig, "10_evaluation_pipeline.png")


# ─────────────────────────────────────────────────────────────────────────────
# RUN ALL
# ─────────────────────────────────────────────────────────────────────────────
if __name__ == "__main__":
    print("Generating diagrams...")
    diagram_system_architecture()
    diagram_ml_pipeline()
    diagram_dataset_construction()
    diagram_feature_extraction()
    diagram_model_training()
    diagram_conversion_aware()
    diagram_flask_request()
    diagram_database_flow()
    diagram_deployment_sequence()
    diagram_evaluation_pipeline()
    print(f"\nAll 10 diagrams saved to: {FIGURES_DIR}/")
