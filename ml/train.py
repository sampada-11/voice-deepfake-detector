"""
train.py
========
Project : Detection of AI-Generated Voice Using Acoustic Features
          and Classical Machine Learning

Responsibility
--------------
This script executes the first classical Machine Learning baseline experiment.
It loads the extracted acoustic features, splits them into training and 
testing sets, and evaluates three baseline algorithms:
  1. Logistic Regression
  2. Support Vector Machine (SVM)
  3. Random Forest

Features
--------
- Uses ONLY the 36 acoustic features (metadata columns are strictly excluded).
- Strictly prevents data leakage by applying StandardScaler *inside* a Pipeline
  for distance/gradient-based models (Logistic Regression, SVM).
- Evaluates models based on Accuracy, Precision, Recall, F1-Score, and ROC-AUC.
- Generates and saves Confusion Matrices and ROC Curves.

Important:
- Random Forest does not require feature scaling.
- The train/test split is stratified to maintain the equal balance of REAL 
  and FAKE classes in both sets.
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
    classification_report, roc_curve, auc
)

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------
FEATURES_CSV = "data/features.csv"
RESULTS_DIR = "results"
CM_DIR = os.path.join(RESULTS_DIR, "confusion_matrices")
ROC_CURVE_PATH = os.path.join(RESULTS_DIR, "roc_curve.png")
COMPARISON_CSV = os.path.join(RESULTS_DIR, "model_comparison.csv")

RANDOM_SEED = 42
TEST_SIZE = 0.20

# Create output directories if they don't exist
os.makedirs(RESULTS_DIR, exist_ok=True)
os.makedirs(CM_DIR, exist_ok=True)


def plot_confusion_matrix(y_true, y_pred, model_name):
    """
    Generate and save a readable confusion matrix for a specific model.
    """
    cm = confusion_matrix(y_true, y_pred)
    plt.figure(figsize=(6, 5))
    
    # We use 'REAL' (0) and 'FAKE' (1) as class names
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues',
                xticklabels=['REAL (0)', 'FAKE (1)'],
                yticklabels=['REAL (0)', 'FAKE (1)'])
    
    plt.title(f'Confusion Matrix - {model_name}')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    plt.tight_layout()
    
    # Save the figure
    safe_name = model_name.replace(" ", "_").lower()
    plt.savefig(os.path.join(CM_DIR, f"{safe_name}_cm.png"), dpi=150)
    plt.close()


def main():
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    print("=" * 70)
    print(" BASELINE MACHINE LEARNING EXPERIMENT ")
    print("=" * 70)
    
    # ── 1. Load Data ────────────────────────────────────────────────────────
    print("\n[1] Loading dataset...")
    df = pd.read_csv(FEATURES_CSV)
    
    metadata_cols = ['label', 'path', 'source_stem', 'duration']
    feature_cols = [c for c in df.columns if c not in metadata_cols]
    
    # Ensure we use exactly the 36 acoustic features
    X = df[feature_cols]
    y = df['label']
    
    print(f"    Total samples: {len(df)}")
    print(f"    Feature count: {X.shape[1]}")
    
    # ── 2. Train-Test Split ─────────────────────────────────────────────────
    print("\n[2] Splitting data into train and test sets...")
    
    # We use stratify=y to ensure the test set has the exact same proportion 
    # of REAL vs FAKE samples as the training set, maintaining our balanced data.
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, 
        test_size=TEST_SIZE, 
        random_state=RANDOM_SEED, 
        stratify=y
    )
    
    print(f"    Train size: {len(X_train)} samples")
    print(f"    Test size : {len(X_test)} samples")
    print(f"    Train class distribution : REAL={sum(y_train==0)}, FAKE={sum(y_train==1)}")
    print(f"    Test class distribution  : REAL={sum(y_test==0)}, FAKE={sum(y_test==1)}")
    
    # ── 3. Define Models ────────────────────────────────────────────────────
    # We define multiple models to compare baseline performance across different 
    # algorithmic approaches (linear, distance-based, and tree-based).
    
    print("\n[3] Initializing models...")
    models = {
        # Logistic Regression requires scaling because it is gradient-based.
        # We put StandardScaler INSIDE the pipeline so it only fits on X_train.
        "Logistic Regression": Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", LogisticRegression(max_iter=1000, random_state=RANDOM_SEED))
        ]),
        
        # SVM with RBF kernel strictly requires scaling because it is distance-based.
        "SVM (RBF)": Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", SVC(kernel="rbf", probability=True, random_state=RANDOM_SEED))
        ]),
        
        # Random Forest is scale-invariant (splits don't care about absolute values).
        # We do not need a StandardScaler here.
        "Random Forest": RandomForestClassifier(n_estimators=200, random_state=RANDOM_SEED)
    }
    
    # ── 4. Train and Evaluate ───────────────────────────────────────────────
    print("\n[4] Training and evaluating models...")
    
    results = []
    roc_data = {}  # Store FPR, TPR, AUC for the combined ROC plot
    
    for name, model in models.items():
        print(f"    -> Training {name}...")
        
        # Train
        t_start = time.time()
        model.fit(X_train, y_train)
        t_train = time.time() - t_start
        
        # Predict
        t_start = time.time()
        y_pred = model.predict(X_test)
        
        # Predict probabilities (for ROC-AUC)
        # All three defined models support predict_proba
        y_proba = model.predict_proba(X_test)[:, 1]
        t_pred = time.time() - t_start
        
        # Calculate Metrics
        # We focus on the positive class (FAKE = 1)
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred)
        rec = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        roc_auc = roc_auc_score(y_test, y_proba)
        
        # Record results
        results.append({
            "Model": name,
            "Accuracy": acc,
            "Precision": prec,
            "Recall": rec,
            "F1": f1,
            "ROC-AUC": roc_auc,
            "Train_Time_s": round(t_train, 4),
            "Test_Time_s": round(t_pred, 4)
        })
        
        # Generate Confusion Matrix
        plot_confusion_matrix(y_test, y_pred, name)
        
        # Calculate ROC curve data
        fpr, tpr, _ = roc_curve(y_test, y_proba)
        roc_data[name] = {"fpr": fpr, "tpr": tpr, "auc": roc_auc}
        
        print(f"       Accuracy: {acc:.4f} | F1: {f1:.4f} | ROC-AUC: {roc_auc:.4f}")
        print("-" * 50)
        print(classification_report(y_test, y_pred, target_names=["REAL", "FAKE"]))
        print("-" * 50)
        
    # ── 5. Combined ROC Curve ───────────────────────────────────────────────
    print("\n[5] Generating combined ROC Curve...")
    plt.figure(figsize=(8, 6))
    
    for name, data in roc_data.items():
        plt.plot(data["fpr"], data["tpr"], lw=2, label=f"{name} (AUC = {data['auc']:.4f})")
        
    # Diagonal reference line (Random Classifier)
    plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--')
    
    plt.xlim([0.0, 1.0])
    plt.ylim([0.0, 1.05])
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('Receiver Operating Characteristic (ROC) - Baseline Models')
    plt.legend(loc="lower right")
    plt.tight_layout()
    plt.savefig(ROC_CURVE_PATH, dpi=150)
    plt.close()
    
    # ── 6. Model Comparison & Selection ─────────────────────────────────────
    print("\n[6] Final Model Comparison...")
    
    results_df = pd.DataFrame(results)
    # Sort descending by F1-Score, since it balances Precision and Recall
    results_df = results_df.sort_values(by="F1", ascending=False).reset_index(drop=True)
    
    # Save to CSV
    results_df.to_csv(COMPARISON_CSV, index=False)
    
    # Print formatted table
    print("\nComparison Table (Sorted by F1-Score):")
    display_df = results_df.copy()
    display_cols = ["Model", "Accuracy", "Precision", "Recall", "F1", "ROC-AUC"]
    print(display_df[display_cols].to_string(index=False, float_format=lambda x: f"{x:.4f}"))
    
    # Identify the best baseline model
    best_model = results_df.iloc[0]
    print("\n======================================================================")
    print(" MODEL SELECTION (BASELINE)")
    print("======================================================================")
    print(f"The best-performing model in this baseline experiment is: {best_model['Model']}")
    print(f"It achieved the highest F1-Score ({best_model['F1']:.4f}) and an ROC-AUC of {best_model['ROC-AUC']:.4f}.")
    print("Accuracy alone is not sufficient; F1 and ROC-AUC demonstrate that this")
    print("model maintains a strong balance between detecting FAKE voices (Recall)")
    print("and avoiding false alarms (Precision).")
    print("======================================================================")
    print(f"\nAll results and plots have been saved to '{os.path.abspath(RESULTS_DIR)}'")


if __name__ == "__main__":
    main()
