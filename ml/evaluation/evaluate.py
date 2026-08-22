"""
evaluate.py
===========
Responsibility
--------------
Load a trained model from models/detector.pkl and produce a comprehensive
evaluation report against a held-out test split.

This module is separate from train.py so that evaluation can be re-run
independently without retraining the model (e.g., to regenerate metrics
for a report or to test a newly swapped model file).

Planned output
--------------
1. Classification report (precision / recall / F1 per class + macro/weighted)
2. Confusion matrix  (printed as a table and optionally saved as an image)
3. ROC-AUC score
4. Per-model comparison table  (if called with a results directory)
5. Optional: save all metrics to ml/evaluation/results.txt

Planned usage
-------------
    python -m ml.evaluation.evaluate

Command-line flags (planned)
----------------------------
  --model    PATH   Path to serialised model      [default: models/detector.pkl]
  --features PATH   Feature CSV for evaluation    [default: data/features.csv]
  --output   PATH   Where to write results.txt    [default: ml/evaluation/results.txt]

Dependencies (not yet installed)
---------------------------------
- scikit-learn >= 1.4
- pandas       >= 2.0
- matplotlib   >= 3.7   (confusion matrix plot)
- seaborn      >= 0.12  (styled confusion matrix heatmap)
- joblib       >= 1.3
"""

# ── Implementation will go here in Stage 4 ───────────────────────────────────
# import joblib
# import pandas as pd
# from sklearn.metrics import (
#     classification_report, confusion_matrix, roc_auc_score
# )
#
# MODEL_PATH   = "models/detector.pkl"
# FEATURES_CSV = "data/features.csv"
#
#
# def evaluate(model_path: str = MODEL_PATH, features_csv: str = FEATURES_CSV):
#     """Load model and feature CSV, print full evaluation report."""
#     raise NotImplementedError("Evaluation not yet implemented.")
#
#
# if __name__ == "__main__":
#     evaluate()
