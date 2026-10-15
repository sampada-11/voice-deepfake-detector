# Voice Deepfake & Scam Defense System ("Is This Scam?")

## 1. Project Overview
This project is an AI-powered scam defense and voice deepfake detection platform designed to protect users—especially seniors and vulnerable individuals—against modern social engineering attacks, digital arrest scams, AI voice cloning, and smishing/phishing threats.

Originally conceived as a classical ML acoustic voice deepfake detector, the system has expanded into a **multi-pillar defense architecture**:
1. **Voice Call Check**: Handcrafted acoustic feature extraction combined with an RBF-SVM classifier + automated speech recognition (ASR) semantic threat analysis.
2. **Message Check**: Heuristic and regex-based NLP engine analyzing SMS and WhatsApp messages for Indian cyber fraud patterns (e.g., electricity cutoff, KYC/PAN expiry, courier customs, digital arrest).
3. **Link Check**: Malicious URL scanner detecting typosquatting of protected Indian brands/banks, URL shorteners, raw IP destinations, and high-risk TLDs.
4. **Traffic Light Fusion Engine**: Synthesizes acoustic predictions and semantic indicators into an intuitive **Red / Amber / Green** warning system with immediate safety actions (e.g., *"HANG UP"*, *"CALL MY SON"*, *"Ask Family?"*).

---

## 2. Problem Statement
The rise of consumer-grade generative AI and voice cloning tools has enabled cybercriminals to orchestrate convincing social engineering attacks using only seconds of targeted audio. Concurrently, Indian citizens face rampant smishing scams (electricity bill disconnection threats, fake bank KYC updates, courier parcel extortion, and "digital arrest" impersonation). 

Detecting these threats requires a multi-layered approach: acoustic verification to determine if a voice is synthetic, paired with linguistic and domain verification to detect extortion and deception tactics.

---

## 3. System Architecture & Detection Pillars

```
                                ┌──────────────────────────────────────────────┐
                                │          User Interface (Web App)            │
                                └──────────────────────┬───────────────────────┘
                                                       │
                 ┌─────────────────────────────────────┼─────────────────────────────────────┐
                 │                                     │                                     │
                 ▼                                     ▼                                     ▼
      ┌─────────────────────┐               ┌─────────────────────┐               ┌─────────────────────┐
      │  Voice Call Check   │               │    Message Check    │               │     Link Check      │
      └──────────┬──────────┘               └──────────┬──────────┘               └──────────┬──────────┘
                 │                                     │                                     │
        ┌────────┴────────┐                            │                                     │
        ▼                 ▼                            │                                     │
 ┌─────────────┐   ┌─────────────┐                     │                                     │
 │ Acoustic ML │   │   NLP ASR   │                     │                                     │
 │ (36 Feats + │   │  Semantic   │                     │                                     │
 │  RBF SVM)   │   │  Keywords   │                     │                                     │
 └──────┬──────┘   └──────┬──────┘                     │                                     │
        │                 │                            │                                     │
        └────────┬────────┘                            │                                     │
                 ▼                                     ▼                                     ▼
        ┌───────────────────────────────────────────────────────────────────────────────────┐
        │                     Multi-Modal Decision & Fusion Engine                         │
        │                       (Red / Amber / Green Traffic Light)                         │
        └──────────────────────────────────────┬────────────────────────────────────────────┘
                                               │
                                               ▼
                                ┌─────────────────────────────┐
                                │ Actionable Senior Alerts &  │
                                │   Safety Recommendations    │
                                └─────────────────────────────┘
```

### Pillar A: Voice Deepfake & Semantic Analysis
- **Acoustic ML Pipeline**:
  `Audio (WAV/MP3/FLAC/OGG) → 16 kHz Mono Resampling → 36 Acoustic Features → StandardScaler → RBF SVM → Real/Fake Probability`
- **NLP ASR & Threat Detection** (`ml/nlp_analysis.py`):
  Audio is transcribed using SpeechRecognition (`recognize_google` tuned to Indian English `en-IN`) and scanned for high-risk coercion categories:
  - **Authority Impersonation**: Police, CBI, TRAI, RBI, Customs, Court, Inspector.
  - **Coercion & Threats**: Arrest, disconnection, jail, frozen account, warrant, penalty.
  - **Secrecy / Isolation**: "Do not tell anyone", "keep confidential", "stay alone".
  - **Urgent Financial Action**: OTP, AnyDesk, QuickSupport, wire transfer, PIN.
- **Fusion Decision**:
  - `label == 'fake'` OR `semantic_risk == 'high'` ➔ **Red Alert** (Computer-generated voice or active extortion detected).
  - `semantic_risk == 'medium'` ➔ **Amber Warning** (Suspicious urgency or action requested).
  - Normal acoustic features and safe content ➔ **Green**.

### Pillar B: Smishing / Text Scam Scanner (`ml/text_analysis.py`)
Analyzes SMS and WhatsApp messages against high-frequency Indian scam patterns:
- **Utility Cut-Off**: Fake electricity/power disconnections (e.g., Mahavitaran, BSNL bill overdue).
- **KYC / PAN Suspension**: Threats of bank account freezing (SBI, HDFC, ICICI).
- **Courier & Customs Extortion**: Fake parcel seizures (FedEx, India Post, customs duty).
- **Lottery / Prize Fraud**: Unsolicited reward announcements.
- **Family Emergency / Digital Arrest**: Bogus hospitalizations or fake police custody bails.

### Pillar C: Malicious Link & Typosquatting Engine (`ml/link_analysis.py`)
Inspects target domains and links for deceptive infrastructure:
- **Brand Typosquatting**: Sequence matching and brand-in-subdomain spoofing targeting critical portals (`sbi.co.in`, `hdfcbank.com`, `incometax.gov.in`, `indiapost.gov.in`, `epfindia.gov.in`, `bsnl.co.in`, `mahadiscom.in`).
- **URL Shorteners**: Masks hidden destinations (`bit.ly`, `tinyurl.com`, `t.co`, `cutt.ly`).
- **Suspicious TLDs**: Detects extensions often weaponized by scammers (`.xyz`, `.top`, `.tk`, `.online`, `.site`, `.buzz`, etc.).
- **IP Address Masquerading**: Blocks naked IP URLs used to evade DNS controls.

---

## 4. Acoustic Feature Engineering
We extract exactly **36 acoustic features** from raw audio waveforms:
- **MFCCs (26)**: 13 mean coefficients + 13 standard deviations (vocal tract spectral envelope).
- **Spectral Centroid (2)**: Mean and standard deviation (perceived sound brightness and timbral mass).
- **Spectral Bandwidth (2)**: Mean and standard deviation (frequency spread).
- **Spectral Rolloff (2)**: Mean and standard deviation (energy cutoff at 85% spectral distribution).
- **Zero-Crossing Rate (2)**: Mean and standard deviation (unvoiced/voiced noise frequency).
- **RMS Energy (2)**: Mean and standard deviation (signal loudness and energy variations).

All audio is normalized and resampled to 16 kHz mono. Clips under 0.5s are rejected to ensure extraction stability.

---

## 5. Dataset & Model Training
- **Dataset**: DeepVoice dataset (`SpeechAntiSpoofingBenchmarks/DeepVoice`).
- **Inspected Dataset**: 5,053 samples (628 REAL, 4,425 FAKE).
- **Balanced Modeling Dataset**: 1,256 samples (628 REAL + 628 FAKE) to prevent class-imbalance bias.
- **Model Comparison**:
  | Model | Accuracy | F1 Score | ROC-AUC |
  | :--- | :---: | :---: | :---: |
  | Logistic Regression | 85.71% | 85.60% | 93.56% |
  | Random Forest | 96.43% | 96.41% | 98.88% |
  | **SVM (RBF Kernel)** | **98.41%** | **98.39%** | **99.27%** |

- **Conversion-Aware Evaluation** (Zero speaker-conversion pair overlap between train & test):
  - **SVM (RBF)**: Accuracy: **96.59%** | F1: **96.65%** | ROC-AUC: **99.31%**
- **Artifacts**: Serialized model saved at `models/detector.pkl` with feature schema enforcement in `models/model_metadata.json`.

---

## 6. Web Application & Senior-Centric UI
The Flask application provides an accessible, high-contrast user interface tailored for rapid comprehension:
- **Multi-Tab Analyzer**: Direct access to Voice Call, Message, and Link testing.
- **Plain-English Explanations**: Clear context explaining *why* a call or message is risky (e.g., *"Police never arrest or threaten over a phone call. Hang up."*).
- **Emergency Action Buttons**: One-click quick actions on Red/Amber flags:
  - 🛑 **HANG UP**: Prompt to immediately terminate the phone call.
  - 👨‍👩‍👧 **CALL MY SON / FAMILY**: Immediate fallback to verify claims with trusted contacts.
  - ❓ **Ask Family?**: Guided second-opinion prompt for ambiguous requests.
- **Transcript & Tactic Badges**: Displays transcribed speech and identified manipulation tactics (e.g., *Authority*, *Urgency*, *Threat*, *IP Masking*).
- **History Log**: Local SQLite persistence (`detections.db`) tracking all processed voice recordings.

---

## 7. Project Structure
```text
voice-deepfake-detector/
|-- data/                         # Raw and processed acoustic datasets
|-- ml/                           # Core ML, NLP, and threat detection modules
|   |-- data_processing/
|   |   |-- build_dataset.py      # HuggingFace dataset processor
|   |   |-- feature_extraction.py # 36-dim acoustic extractor (librosa/soundfile)
|   |   `-- inspect_dataset.py    # Dataset exploration and balance checks
|   |-- evaluation/
|   |   |-- conversion_aware_evaluation.py # Unseen speaker pair evaluation
|   |   `-- evaluate.py           # Stratified model evaluation
|   |-- link_analysis.py          # URL, typosquatting & TLD threat engine
|   |-- nlp_analysis.py           # Speech recognition & semantic scam analysis
|   |-- text_analysis.py          # Smishing, SMS & WhatsApp fraud parser
|   |-- train.py                  # Model training and hyperparameter search
|   `-- train_final_model.py      # Final RBF-SVM training & serialization
|-- models/
|   |-- detector.pkl              # Production RBF-SVM model pipeline
|   `-- model_metadata.json       # Feature ordering and metadata schema
|-- notebooks/
|   `-- 01_eda.ipynb              # Exploratory data analysis notebook
|-- sample_audio/                 # Sample real and synthetic audio clips
|-- static/                       # CSS stylesheets and interactive JavaScript
|   |-- css/                      # Custom dark-theme styling
|   `-- js/main.js                # Async AJAX handling, tabs & UI renderers
|-- templates/                    # Jinja2 HTML templates
|   |-- about.html                # Methodology and educational use cases
|   |-- dashboard.html            # Core multi-pillar detection dashboard
|   |-- history.html              # SQLite past detection logs
|   `-- index.html                # Landing page
|-- app.py                        # Flask server and API endpoints
|-- test_app.py                   # Automated unit and integration test suite
|-- requirements.txt              # Project dependencies
`-- README.md                     # Comprehensive project documentation
```

---

## 8. Installation & Setup

### Prerequisites
- Python 3.10 – 3.14
- Active internet connection (required for initial ASR transcription via SpeechRecognition)

### Setup Steps
1. **Clone the repository and enter directory**:
   ```bash
   git clone https://github.com/sampada-11/voice-deepfake-detector.git
   cd voice-deepfake-detector
   ```

2. **Create and activate a virtual environment**:
   - On Windows (PowerShell):
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\activate
     ```
   - On Linux/macOS:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Verify installation by running the test suite**:
   ```bash
   python test_app.py
   ```
   *(All 13 automated tests should pass)*

5. **Start the application**:
   ```bash
   python app.py
   ```

6. **Open in browser**:
   Navigate to [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 9. API Endpoints

| Method | Endpoint | Description | Request Payload | Response |
| :--- | :--- | :--- | :--- | :--- |
| `POST` | `/analyze` | Upload audio for deepfake + semantic check | `multipart/form-data` (`audio` file) | `{ result, confidence, verdict, reason, transcript, tactics }` |
| `POST` | `/analyze_text` | Scan SMS/WhatsApp text for smishing | `application/json` (`{"text": "..."}`) | `{ verdict, reason, category, tactics, threat_score }` |
| `POST` | `/analyze_link` | Inspect URL for spoofing & shorteners | `application/json` (`{"url": "..."}`) | `{ verdict, reason, domain, tactics }` |
| `GET` | `/history` | View previous audio detection records | None | Rendered HTML history table |

---

## 10. Technology Stack
- **Backend & API**: Python 3, Flask, Werkzeug, SQLite
- **Audio Processing**: librosa, soundfile
- **Machine Learning**: Scikit-learn (SVM, StandardScaler), NumPy, Pandas, Joblib
- **Speech & NLP**: SpeechRecognition (Google ASR API), Regular Expressions
- **Frontend**: HTML5, Vanilla JavaScript (ES6+), Bootstrap 5, FontAwesome

---

## 11. Limitations & Future Scope
- **Audio Constraints**: Minimum 0.5s audio length required. Extreme background noise or music can affect acoustic feature extraction and transcription.
- **ASR Latency**: Cloud ASR depends on internet connectivity; local offline STT (such as Whisper or Vosk) can be integrated in future revisions.
- **Zero-Day Generators**: Advanced vocoders and neural speech synthesizers with unseen acoustic artifacts may require continuous retraining with expanded datasets.
- **Future Improvements**:
  - Offline local Whisper integration for end-to-end air-gapped speech recognition.
  - Integration with crowdsourced spam databases (e.g., Chakshu / National Cyber Crime Reporting Portal).
  - Browser extension and Android accessibility service for real-time call warning overlays.
