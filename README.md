# Voice Deepfake Detector

## 1. Project Overview
This system detects whether an uploaded voice recording is REAL or AI-GENERATED/FAKE using handcrafted acoustic features and classical machine learning. 

*Note: The original repository used a pretrained deep-learning audio classifier. This version was completely transformed into a classical ML pipeline to study and demonstrate feature engineering and traditional ML classification. It should not be expected to detect every AI voice generator flawlessly.*

## 2. Problem Statement
The proliferation of AI voice cloning has made it possible to generate convincing fake voices of real people using only seconds of audio. Distinguishing human speech from AI-generated deepfake speech is a critical challenge in preventing fraud and social engineering attacks.

## 3. Project Objective
The objective of this project is to investigate whether handcrafted acoustic characteristics, combined with classical ML algorithms, can effectively distinguish real and synthetic speech.

## 4. Machine Learning Pipeline
The detection system relies on the following classical pipeline:
`Audio → Audio preprocessing → Acoustic feature extraction → 36-dimensional feature vector → StandardScaler → Classical ML classifier → REAL / FAKE prediction → Confidence score`

Feature extraction is performed natively using `librosa` and `soundfile`.

## 5. Dataset
The project utilizes the **DeepVoice** dataset (SpeechAntiSpoofingBenchmarks/DeepVoice).
- Original dataset samples inspected: 5,053
- REAL: 628
- FAKE: 4,425
- Audio sampling rate: 16 kHz (mono)
- Feature-building dataset used for modeling: 1,256 samples
- Final modeling dataset: 628 REAL + 628 FAKE

*Reason for balancing*: The final dataset was balanced to avoid the strong original class imbalance affecting model learning. The modeling dataset is a balanced subset of the inspected dataset.

## 6. Feature Engineering
We extract exactly **36 acoustic features** from the raw audio waveform:
- 13 MFCC means
- 13 MFCC standard deviations
- 2 spectral centroid statistics (mean, std)
- 2 spectral bandwidth statistics (mean, std)
- 2 spectral rolloff statistics (mean, std)
- 2 zero-crossing-rate statistics (mean, std)
- 2 RMS energy statistics (mean, std)

These features are useful for representing acoustic characteristics because they quantify the physical properties of the sound wave, including the spectral envelope (MFCCs), brightness, frequency spread, and energy variations that often differ between natural vocal tracts and synthetic vocoders.

## 7. Exploratory Data Analysis
- The dataset contained no NaN values and no infinite values.
- The final modeling dataset was perfectly balanced.
- Analysis revealed feature-scale differences, requiring standardization.
- Some acoustic features were strongly correlated.
- Spectral features showed substantial class-wise differences between REAL and FAKE samples.
- Outliers were retained rather than automatically removed.

*(Note: These features demonstrated discriminative capability on this specific dataset distribution, but are not claimed to be universally discriminative.)*

## 8. Models Compared
Three models were evaluated during the baseline testing:

### Logistic Regression
- Accuracy: 85.71%
- F1: 85.60%
- ROC-AUC: 93.56%

### SVM (RBF)
- Accuracy: 98.41%
- F1: 98.39%
- ROC-AUC: 99.27%

### Random Forest
- Accuracy: 96.43%
- F1: 96.41%
- ROC-AUC: 98.88%

**SVM (RBF)** was selected as the final model based on its superior baseline evaluation performance.

## 9. Conversion-Aware Evaluation
To test the model's robustness, a second evaluation was performed where fake conversion pairs (source speaker to target speaker) were entirely held out from training.
- Train conversion pairs: 42
- Held-out conversion pairs: 11
- No conversion-pair overlap between train and test.

**Results:**
- **SVM:** Accuracy: 96.59%, F1: 96.65%, ROC-AUC: 99.31%
- **Random Forest:** Accuracy: 96.59%, F1: 96.68%, ROC-AUC: 99.11%
- **Logistic Regression:** Accuracy: 82.95%, F1: 81.93%, ROC-AUC: 93.32%

This provides a more challenging evaluation of generalization across unseen conversion pairs. This does not guarantee universal real-world generalization.

## 10. Final Model
- **Model:** SVM with RBF kernel
- **Pipeline:** Includes a `StandardScaler` applied prior to the SVM.
- **Saved as:** `models/detector.pkl` (approx 92 KB)
- **Metadata:** `models/model_metadata.json` stores the exact 36 feature names/order to prevent inference feature-order bugs.

## 11. Web Application Architecture
The deployment architecture is entirely classical and local:
`Browser → Flask → Audio validation → Feature extraction → Saved SVM pipeline → Prediction → SQLite history → JSON response → Frontend result display`

The frontend utilizes the existing Flask, Jinja, and Bootstrap structure.

## 12. Application Features
- Audio upload (WAV, MP3, OGG, FLAC)
- REAL/FAKE classification
- Confidence score based on the model's estimated class probability
- Audio duration calculation
- Prediction history
- SQLite logging
- Minimum audio duration validation (rejects <0.5s audio)
- Temporary upload cleanup.

## 13. Installation
To run the project on Windows:

```powershell
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
*Note: `models/detector.pkl` must exist in the directory before starting the application.*

## 14. Project Structure
```text
voice-deepfake-detector/
|-- data/
|-- ml/
|   |-- data_processing/
|   |   |-- build_dataset.py
|   |   |-- feature_extraction.py
|   |   `-- inspect_dataset.py
|   |-- evaluation/
|   |   |-- conversion_aware_evaluation.py
|   |   `-- evaluate.py
|   |-- train.py
|   `-- train_final_model.py
|-- models/
|   |-- detector.pkl
|   `-- model_metadata.json
|-- notebooks/
|   `-- 01_eda.ipynb
|-- results/
|-- static/
|-- templates/
|-- app.py
|-- requirements.txt
`-- README.md
```

## 15. Results
- **Official model evaluation:**
  - Random stratified split: **98.41% accuracy**
  - Conversion-aware evaluation: **96.59% accuracy**
- **Deployment smoke test:**
  - 5/6 valid dataset samples were correct = 83.3% *(Note: explicitly state this is NOT the official model accuracy and is only a small local integration test)*.

## 16. Limitations
- The dataset is limited. The balanced modeling dataset consists of only 1,256 samples.
- Dataset-specific artifacts may influence performance. Results should not be interpreted as a universal detection capability.
- Very short audio clips below 0.5 seconds are rejected to ensure feature extraction stability.
- The system uses handcrafted acoustic features rather than raw-audio deep learning.
- New unseen voice-generation systems may behave differently.

## 17. Future Improvements
- Larger and more diverse datasets
- Additional handcrafted acoustic features
- Hyperparameter tuning and Cross-validation
- Calibration of confidence scores
- Testing on recordings from different environments
- Comparison with additional classical ML models
- Better threshold analysis and robustness testing with noise/compression.

## 18. Technology Stack
Python, Flask, librosa, soundfile, NumPy, Pandas, Scikit-learn, Joblib, SQLite, HTML/CSS/JavaScript, Bootstrap.

## 19. Academic Note
This project demonstrates end-to-end applied machine learning, including data preprocessing, feature engineering, exploratory data analysis (EDA), classification, model comparison, evaluation metrics, train/test splitting, generalization testing, model serialization, and deployment through a Flask web application.
