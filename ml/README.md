# ScamShield: Voice Deepfake Detection Using Acoustic Features and Classical Machine Learning

## Project Scope

This module of ScamShield builds a voice deepfake detector using **handcrafted acoustic features** and
**classical machine learning classifiers** — no deep learning, no neural networks, no
pretrained transformer models.

The trained model is served through a Flask web application that accepts audio file uploads
and returns a real / fake classification with a confidence percentage.

---

## Dataset — DEEP-VOICE

The dataset used is **DEEP-VOICE**, which contains:

| Split | Description |
|-------|-------------|
| `data/real/` | Genuine human speech recordings |
| `data/fake/` | RVC-generated (Retrieval-based Voice Conversion) synthetic speech |

> **Note:** The dataset is NOT committed to the repository.  
> Place audio files in `data/real/` and `data/fake/` manually before running any scripts.

---

## ML Pipeline

```
Audio file  (.wav / .mp3 / .ogg / .flac)
    │
    ▼
┌─────────────────────────────────────┐
│  Audio Preprocessing                │
│  • Resample → 22 050 Hz             │
│  • Convert to mono                  │
│  • Trim silence  (top_db = 20)      │
│  • Enforce minimum duration 0.5 s   │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│  Acoustic Feature Extraction        │  ← feature_extraction.py
│  • MFCCs (40 coeff, mean + std)     │
│  • Delta-MFCCs  (mean + std)        │
│  • Spectral Centroid  (mean + std)  │
│  • Spectral Rolloff   (mean + std)  │
│  • Spectral Bandwidth (mean + std)  │
│  • Zero-Crossing Rate (mean + std)  │
│  • Chroma STFT (12 bins, mean+std)  │
│  • RMS Energy  (mean + std)         │
│                                     │
│  Output: 194-dimensional vector     │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│  Feature Dataset                    │  ← build_dataset.py
│  data/features.csv                  │
│  (one row per audio file)           │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│  Exploratory Data Analysis          │  ← notebooks/eda.ipynb
│  • Class balance check              │
│  • Feature distributions            │
│  • Correlation heatmap              │
│  • PCA / t-SNE visualisation        │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│  Classical ML Training              │  ← train.py
│  • 80/20 stratified train/test split│
│  • StandardScaler (fit on train)    │
│  • Models compared:                 │
│    – Random Forest                  │
│    – SVM (RBF kernel)               │
│    – Logistic Regression            │
│    – Gradient Boosting              │
│    – K-Nearest Neighbours           │
│  • GridSearchCV (5-fold CV) on best │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│  Model Comparison & Evaluation      │  ← evaluation/evaluate.py
│  • Accuracy, Precision, Recall, F1  │
│  • Confusion matrix                 │
│  • ROC-AUC score                    │
│  • Per-model comparison table       │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│  Best model serialised              │
│  models/detector.pkl                │
│  (sklearn Pipeline:                 │
│   StandardScaler + Classifier)      │
└─────────────────────────────────────┘
    │
    ▼
┌─────────────────────────────────────┐
│  Flask Deployment                   │  ← app.py  (modified in later stage)
│  POST /analyze                      │
│  • Load detector.pkl at startup     │
│  • extract_features(uploaded_file)  │
│  • model.predict_proba(features)    │
│  • Return {result, confidence}      │
└─────────────────────────────────────┘
```

---

## Directory Structure

```
scamshield/
│
├── app.py                          Flask web application
├── requirements.txt                Python dependencies
│
├── ml/                             All ML code lives here
│   ├── __init__.py
│   ├── train.py                    Training entry-point
│   ├── data_processing/
│   │   ├── __init__.py
│   │   ├── feature_extraction.py   extract_features(filepath) → np.ndarray
│   │   └── build_dataset.py        Walk data/ → write data/features.csv
│   ├── evaluation/
│   │   ├── __init__.py
│   │   └── evaluate.py             Load model, print metrics report
│   └── models/                     (reserved for future model sub-classes)
│
├── models/                         Serialised model artifacts
│   └── detector.pkl                Output of train.py  (gitignored)
│
├── data/                           Dataset root  (gitignored)
│   ├── real/                       Genuine speech  (label = 0)
│   ├── fake/                       Synthetic speech (label = 1)
│   └── features.csv                Built by build_dataset.py
│
├── notebooks/                      Jupyter notebooks for EDA & reporting
│   └── eda.ipynb                   (to be created)
│
├── templates/                      Jinja2 HTML templates
├── static/                         CSS / JS assets
└── .gitignore
```

---

## What We Are NOT Using

| Technology | Reason excluded |
|------------|-----------------|
| CNN / RNN / LSTM | Deep learning — out of scope |
| Transformers | Deep learning — out of scope |
| Wav2Vec / Wav2Vec2 | Deep learning — out of scope |
| Whisper | Deep learning — out of scope |
| Hugging Face pretrained models | Deep learning — out of scope |
| Fine-tuning | Deep learning — out of scope |

---

## Running the Pipeline (planned — not yet implemented)

```bash
# Step 1 — Install dependencies
pip install -r requirements.txt

# Step 2 — Place DEEP-VOICE dataset into data/real/ and data/fake/

# Step 3 — Extract features from all audio files
python -m ml.data_processing.build_dataset

# Step 4 — Train and compare classifiers, save best model
python -m ml.train

# Step 5 — Evaluate the saved model
python -m ml.evaluation.evaluate

# Step 6 — Run the Flask web application
python app.py
```

---

## Technology Stack

| Component | Library / Tool |
|-----------|---------------|
| Audio loading & feature extraction | librosa |
| Numerical computing | numpy |
| Data manipulation | pandas |
| Classical ML models | scikit-learn |
| Model serialisation | joblib |
| Progress bars | tqdm |
| Web framework | Flask |
| Database | SQLite (built-in) |
| Notebooks | Jupyter |
