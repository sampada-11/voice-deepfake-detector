"""
train_final_model.py
====================
Project : Detection of AI-Generated Voice Using Acoustic Features
          and Classical Machine Learning

Responsibility
--------------
This script executes the final training pipeline for the selected primary model:
Support Vector Machine (SVM) with RBF kernel.

It performs the following:
1. Loads and validates the 36 acoustic features.
2. Splits the data using the standard 80/20 stratified split.
3. Trains a Pipeline (StandardScaler + SVC).
4. Evaluates the final model and saves the metrics.
5. Persists the complete Pipeline to `models/detector.pkl` using joblib.
6. Verifies that the saved model can be loaded and produces identical predictions.
7. Saves comprehensive model metadata.
"""

import os
import json
import time
import joblib
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, confusion_matrix,
    classification_report
)

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
FEATURES_CSV = "data/features.csv"
RESULTS_DIR = "results"
MODELS_DIR = "models"
FINAL_EVAL_JSON = os.path.join(RESULTS_DIR, "final_model_evaluation.json")
FINAL_CM_PATH = os.path.join(RESULTS_DIR, "final_svm_confusion_matrix.png")
MODEL_PATH = os.path.join(MODELS_DIR, "detector.pkl")
METADATA_PATH = os.path.join(MODELS_DIR, "model_metadata.json")

RANDOM_SEED = 42
TEST_SIZE = 0.20

os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(MODELS_DIR, exist_ok=True)


def plot_confusion_matrix(y_true, y_pred, path):
    """Generate and save the final confusion matrix."""
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=['REAL (0)', 'FAKE (1)'],
                yticklabels=['REAL (0)', 'FAKE (1)'])
    plt.title('Final Model Confusion Matrix - SVM (RBF)')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    plt.savefig(path, dpi=150)
    plt.close()


def main():
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print("=" * 70)
    print(" FINAL MODEL TRAINING & PERSISTENCE (SVM RBF) ")
    print("=" * 70)
    
    # ── 1. Load Data ────────────────────────────────────────────────────────
    print("\n[1] Loading dataset...")
    if not os.path.exists(FEATURES_CSV):
        raise FileNotFoundError(f"Dataset not found at {FEATURES_CSV}")
        
    df = pd.read_csv(FEATURES_CSV)
    
    # Validation checks
    if df.isna().any().any():
        raise ValueError("Dataset contains NaN values.")
    if np.isinf(df.select_dtypes(include=[np.number])).any().any():
        raise ValueError("Dataset contains Infinite values.")
    
    metadata_cols = ['label', 'path', 'source_stem', 'duration']
    feature_cols = [c for c in df.columns if c not in metadata_cols]
    
    if len(feature_cols) != 36:
        raise ValueError(f"Expected exactly 36 acoustic features, found {len(feature_cols)}.")
        
    print("    Data validation passed: No NaNs, No Infs, Feature count is exactly 36.")
    
    X = df[feature_cols]
    y = df['label']
    
    print(f"    Total dataset size: {len(df)}")
    
    # ── 2. Train-Test Split ─────────────────────────────────────────────────
    print("\n[2] Splitting data into train and test sets...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, 
        test_size=TEST_SIZE, 
        random_state=RANDOM_SEED, 
        stratify=y
    )
    
    print(f"    Training size : {len(X_train)} samples")
    print(f"    Test size     : {len(X_test)} samples")
    print(f"    Train class distribution : REAL={sum(y_train==0)}, FAKE={sum(y_train==1)}")
    print(f"    Test class distribution  : REAL={sum(y_test==0)}, FAKE={sum(y_test==1)}")
    
    # ── 3. Final Model Pipeline ─────────────────────────────────────────────
    print("\n[3] Building final sklearn Pipeline...")
    final_pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("classifier", SVC(kernel="rbf", probability=True, random_state=RANDOM_SEED))
    ])
    
    # ── 4. Train ────────────────────────────────────────────────────────────
    print("\n[4] Fitting model on X_train...")
    t_start = time.time()
    final_pipeline.fit(X_train, y_train)
    t_train = time.time() - t_start
    print(f"    Training completed in {t_train:.4f} seconds.")
    
    # ── 5. Final Evaluation ─────────────────────────────────────────────────
    print("\n[5] Evaluating final model on X_test...")
    y_pred = final_pipeline.predict(X_test)
    y_proba = final_pipeline.predict_proba(X_test)[:, 1]
    
    acc = accuracy_score(y_test, y_pred)
    prec = precision_score(y_test, y_pred)
    rec = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    roc_auc = roc_auc_score(y_test, y_proba)
    
    metrics = {
        "Accuracy": round(acc, 4),
        "Precision": round(prec, 4),
        "Recall": round(rec, 4),
        "F1": round(f1, 4),
        "ROC-AUC": round(roc_auc, 4)
    }
    
    with open(FINAL_EVAL_JSON, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=4)
        
    plot_confusion_matrix(y_test, y_pred, FINAL_CM_PATH)
    
    print("    Final Evaluation Metrics (Saved to JSON):")
    for k, v in metrics.items():
        print(f"      - {k}: {v:.4f}")
        
    print("\nClassification Report:")
    print("-" * 50)
    print(classification_report(y_test, y_pred, target_names=["REAL", "FAKE"]))
    print("-" * 50)
    
    # ── 6. Persist the Model ────────────────────────────────────────────────
    print("\n[6] Persisting model to disk...")
    joblib.dump(final_pipeline, MODEL_PATH)
    model_size_mb = os.path.getsize(MODEL_PATH) / (1024 * 1024)
    print(f"    Model saved to {MODEL_PATH} ({model_size_mb:.2f} MB)")
    
    # Verification
    print("    Verifying serialization...")
    loaded_model = joblib.load(MODEL_PATH)
    
    # Check predictions on a subset of test data
    subset_X = X_test.head(10)
    original_preds = final_pipeline.predict(subset_X)
    loaded_preds = loaded_model.predict(subset_X)
    
    original_probas = final_pipeline.predict_proba(subset_X)[:, 1]
    loaded_probas = loaded_model.predict_proba(subset_X)[:, 1]
    
    if np.array_equal(original_preds, loaded_preds) and np.allclose(original_probas, loaded_probas):
        print("    [SUCCESS] Loaded model predictions completely match the original model!")
        print("    [SUCCESS] predict_proba() verified successfully.")
    else:
        raise RuntimeError("Model verification failed! Loaded model outputs differ.")
        
    # ── 7. Save Model Metadata ──────────────────────────────────────────────
    print("\n[7] Generating Model Metadata...")
    metadata = {
        "model_name": "SVM",
        "kernel": "rbf",
        "dataset": "SpeechAntiSpoofingBenchmarks/DeepVoice",
        "num_features": len(feature_cols),
        "feature_order": feature_cols,  # Critical for inference
        "feature_type": [
            "MFCC mean",
            "MFCC standard deviation",
            "Spectral Centroid",
            "Spectral Bandwidth",
            "Spectral Rolloff",
            "Zero Crossing Rate",
            "RMS Energy"
        ],
        "labels": {
            "0": "real",
            "1": "fake"
        },
        "train_test_split": {
            "test_size": TEST_SIZE,
            "random_state": RANDOM_SEED,
            "stratified": True
        },
        "final_metrics": metrics
    }
    
    with open(METADATA_PATH, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=4)
        
    print(f"    Metadata saved to {METADATA_PATH}")
    
    print("\n======================================================================")
    print(" FINAL PIPELINE COMPLETED SUCCESSFULLY")
    print("======================================================================")

if __name__ == "__main__":
    main()
