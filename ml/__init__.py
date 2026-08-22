"""
ml package — Classical ML pipeline for Voice Deepfake Detection.

This package contains all machine-learning related code for the project
"Detection of AI-Generated Voice Using Acoustic Features and Classical
Machine Learning".

Sub-packages
------------
data_processing : audio loading, feature extraction, dataset building
evaluation      : model evaluation, metrics, comparison utilities

Top-level modules
-----------------
train.py : end-to-end training script (feature extraction → model training
           → serialisation of the best model)

Dataset
-------
The project uses the DEEP-VOICE dataset, which contains genuine human speech
recordings and RVC-generated synthetic speech recordings.

Pipeline overview
-----------------
Audio file
  └─► preprocessing  (resampling, mono conversion)
        └─► feature extraction  (MFCCs, spectral features, ZCR, …)
              └─► feature dataset  (CSV / NumPy arrays)
                    └─► classical ML training  (SVM, Random Forest, …)
                          └─► model comparison & evaluation
                                └─► best model serialised to models/detector.pkl
                                      └─► loaded by Flask app (app.py) at runtime
"""
