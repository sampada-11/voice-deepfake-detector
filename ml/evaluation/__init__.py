"""
evaluation sub-package.

Responsibilities
----------------
evaluate.py
    Loads a trained model from models/detector.pkl, runs it against a held-out
    test set, and produces the full evaluation report:

      - Accuracy, Precision, Recall, F1-score (per class + macro/weighted)
      - Confusion matrix
      - ROC-AUC score
      - Per-model comparison table (when called after train.py)

    Results are printed to stdout and optionally saved to
    ml/evaluation/results.txt for submission purposes.
"""
