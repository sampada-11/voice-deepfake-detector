"""
conversion_aware_evaluation.py
==============================
Project : Detection of AI-Generated Voice Using Acoustic Features
          and Classical Machine Learning

Responsibility
--------------
This script executes a "Conversion-Aware Evaluation" to investigate whether 
the random stratified baseline gives overly optimistic results because 
samples from the same fake conversion pair appear in both training and testing.

A conversion pair (source_stem) represents a specific source->target voice conversion.
It does NOT necessarily represent an individual speaker identity.

This experiment tests whether the acoustic features can generalize to 
unseen fake conversion pairs.

Pipeline
--------
- Groups FAKE samples by source_stem.
- Randomly splits the 56 conversion pairs (80% train, 20% test).
- Splits REAL samples randomly (80/20) to maintain class balance.
- Trains the same baseline models (LR, SVM, RF).
- Compares performance against the random split baseline.
"""

import os
import time
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, confusion_matrix,
    classification_report, roc_curve
)

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
FEATURES_CSV = "data/features.csv"
BASELINE_CSV = "results/model_comparison.csv"
RESULTS_DIR = "results"
CM_DIR = os.path.join(RESULTS_DIR, "conversion_aware_confusion_matrices")
ROC_CURVE_PATH = os.path.join(RESULTS_DIR, "conversion_aware_roc_curve.png")
COMPARISON_CSV = os.path.join(RESULTS_DIR, "conversion_aware_model_comparison.csv")

RANDOM_SEED = 42

os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(CM_DIR, exist_ok=True)


def plot_confusion_matrix(y_true, y_pred, model_name):
    """Generate and save a confusion matrix for the conversion-aware split."""
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=['REAL (0)', 'FAKE (1)'],
                yticklabels=['REAL (0)', 'FAKE (1)'])
    plt.title(f'Conversion-Aware Confusion Matrix\n{model_name}')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    safe_name = model_name.replace(" ", "_").lower()
    plt.savefig(os.path.join(CM_DIR, f"{safe_name}_conversion_aware_cm.png"), dpi=150)
    plt.close()


def main():
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print("=" * 80)
    print(" CONVERSION-AWARE EVALUATION EXPERIMENT ")
    print("=" * 80)
    print("Note: source_stem represents a specific source->target fake conversion pair,")
    print("      not necessarily an individual speaker identity.\n")
    
    # ── 1. Load Data ────────────────────────────────────────────────────────
    print("[1] Loading dataset...")
    df = pd.read_csv(FEATURES_CSV)
    
    metadata_cols = ['label', 'path', 'source_stem', 'duration']
    feature_cols = [c for c in df.columns if c not in metadata_cols]
    
    # ── 2. Conversion-Aware Split ───────────────────────────────────────────
    print("\n[2] Constructing conversion-aware split...")
    
    # Isolate FAKE and REAL
    df_fake = df[df['label'] == 1].copy()
    df_real = df[df['label'] == 0].copy()
    
    # FAKE Split based on source_stem
    unique_stems = df_fake['source_stem'].dropna().unique().tolist()
    # 80/20 split of the 56 conversion pairs
    train_stems, test_stems = train_test_split(
        unique_stems, test_size=0.20, random_state=RANDOM_SEED
    )
    
    fake_train = df_fake[df_fake['source_stem'].isin(train_stems)]
    fake_test = df_fake[df_fake['source_stem'].isin(test_stems)]
    
    # Validation: intersection must be empty
    intersection = set(train_stems).intersection(set(test_stems))
    print("    Validating split intersection (must be empty):", intersection)
    assert len(intersection) == 0, "Data Leakage: Source stems overlap in train/test!"
    
    # REAL Split based on pure randomness (80/20) to preserve balance
    real_train, real_test = train_test_split(
        df_real, test_size=0.20, random_state=RANDOM_SEED
    )
    
    # Combine
    train_df = pd.concat([real_train, fake_train]).sample(frac=1, random_state=RANDOM_SEED).reset_index(drop=True)
    test_df = pd.concat([real_test, fake_test]).sample(frac=1, random_state=RANDOM_SEED).reset_index(drop=True)
    
    X_train = train_df[feature_cols]
    y_train = train_df['label']
    X_test = test_df[feature_cols]
    y_test = test_df['label']
    
    print(f"    Train conversion pairs : {len(train_stems)}")
    print(f"    Test conversion pairs  : {len(test_stems)}")
    print(f"    Held-out pairs         : {test_stems}")
    print("-" * 50)
    print(f"    Train size : {len(train_df)}")
    print(f"    Test size  : {len(test_df)}")
    print(f"    Train balance : REAL={sum(y_train==0)}, FAKE={sum(y_train==1)}")
    print(f"    Test balance  : REAL={sum(y_test==0)}, FAKE={sum(y_test==1)}")
    
    # ── 3. Models Setup ─────────────────────────────────────────────────────
    print("\n[3] Initializing identical baseline models...")
    models = {
        "Logistic Regression": Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(max_iter=1000, random_state=RANDOM_SEED))
        ]),
        "SVM (RBF)": Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", SVC(kernel="rbf", probability=True, random_state=RANDOM_SEED))
        ]),
        "Random Forest": RandomForestClassifier(n_estimators=200, random_state=RANDOM_SEED)
    }
    
    # ── 4. Train and Evaluate ───────────────────────────────────────────────
    print("\n[4] Training and evaluating on unseen conversion pairs...")
    
    results = []
    roc_data = {}
    
    for name, model in models.items():
        print(f"    -> {name}...")
        
        # Train
        model.fit(X_train, y_train)
        
        # Predict
        y_pred = model.predict(X_test)
        y_proba = model.predict_proba(X_test)[:, 1]
        
        # Metrics
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred)
        rec = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        roc_auc = roc_auc_score(y_test, y_proba)
        
        results.append({
            "Model": name,
            "Accuracy": acc,
            "Precision": prec,
            "Recall": rec,
            "F1": f1,
            "ROC-AUC": roc_auc
        })
        
        plot_confusion_matrix(y_test, y_pred, name)
        fpr, tpr, _ = roc_curve(y_test, y_proba)
        roc_data[name] = {"fpr": fpr, "tpr": tpr, "auc": roc_auc}
        
        print(f"       Accuracy: {acc:.4f} | F1: {f1:.4f} | ROC-AUC: {roc_auc:.4f}")
        print(f"       FAKE Precision: {prec:.4f} | FAKE Recall: {rec:.4f}")
        
    # ── 5. Combined ROC Curve ───────────────────────────────────────────────
    print("\n[5] Generating combined Conversion-Aware ROC Curve...")
    plt.figure(figsize=(8, 6))
    for name, data in roc_data.items():
        plt.plot(data["fpr"], data["tpr"], lw=2, label=f"{name} (AUC = {data['auc']:.4f})")
    plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('ROC - Conversion-Aware Evaluation')
    plt.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(ROC_CURVE_PATH, dpi=150)
    plt.close()
    
    # ── 6. Baseline Comparison ──────────────────────────────────────────────
    print("\n[6] Comparing against Random Split Baseline...")
    conv_df = pd.DataFrame(results)
    conv_df.to_csv(COMPARISON_CSV, index=False)
    
    try:
        base_df = pd.read_csv(BASELINE_CSV)
        comparison_records = []
        
        for name in models.keys():
            b_row = base_df[base_df["Model"] == name].iloc[0]
            c_row = conv_df[conv_df["Model"] == name].iloc[0]
            
            comparison_records.append({
                "Model": name,
                "Random Split Accuracy": b_row["Accuracy"],
                "Conversion-Aware Accuracy": c_row["Accuracy"],
                "Abs Change (Acc)": c_row["Accuracy"] - b_row["Accuracy"],
                "Random Split F1": b_row["F1"],
                "Conversion-Aware F1": c_row["F1"],
                "Abs Change (F1)": c_row["F1"] - b_row["F1"],
                "Random Split ROC-AUC": b_row["ROC-AUC"],
                "Conversion-Aware ROC-AUC": c_row["ROC-AUC"],
                "Abs Change (AUC)": c_row["ROC-AUC"] - b_row["ROC-AUC"]
            })
            
        comp_df = pd.DataFrame(comparison_records)
        
        print("\nPerformance Change Comparison:")
        display_cols = [
            "Model", "Random Split Accuracy", "Conversion-Aware Accuracy", "Abs Change (Acc)",
            "Random Split F1", "Conversion-Aware F1", "Abs Change (F1)"
        ]
        print(comp_df[display_cols].to_string(index=False, float_format=lambda x: f"{x:+.4f}" if "Change" in str(x) else f"{x:.4f}"))
        
    except Exception as e:
        print(f"Could not load baseline comparison data: {e}")
        
    # ── 7. Interpretation ───────────────────────────────────────────────────
    print("\n======================================================================")
    print(" INTERPRETATION")
    print("======================================================================")
    print("1. The initial random stratified evaluation measured performance when ")
    print("   train and test samples could potentially share characteristics from ")
    print("   the exact same fake conversion pairs.")
    print("2. This conversion-aware evaluation strictly tests whether the models ")
    print("   can generalize to fake conversion pairs entirely unseen during training.")
    print("3. A performance decrease indicates that the initial random split ")
    print("   benefited from shared, dataset-specific conversion characteristics.")
    print("4. Conversely, if performance remains high, it suggests the extracted ")
    print("   acoustic features capture generalized artifacts of deepfake generation")
    print("   across different types of conversions in this DEEP-VOICE dataset.")
    print("======================================================================")
    print(f"\nAll conversion-aware results saved to '{os.path.abspath(RESULTS_DIR)}'")

if __name__ == "__main__":
    main()
