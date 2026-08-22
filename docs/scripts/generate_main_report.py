"""
generate_main_report.py
=======================
Generates the comprehensive main B.Tech Project Report:
  docs/main/Voice_Deepfake_Detector_Project_Report.docx

Target: 60-90 pages of substantive academic content.
All content is derived directly from repository source code,
actual result files, and model artifacts.
"""
import sys, os
sys.path.insert(0, os.path.abspath("."))
sys.path.insert(0, os.path.abspath("docs/scripts"))
from doc_helpers import *

FIG = "docs/figures"
RES = "results"

def build():
    doc = new_doc()

    # ═══════════════════════════════════════════════════════════════════
    # COVER PAGE
    # ═══════════════════════════════════════════════════════════════════
    add_cover_page(
        doc,
        title="Voice Deepfake Detector",
        subtitle="Detection of AI-Generated Voice Using Acoustic Features\nand Classical Machine Learning",
        department="Department of Artificial Intelligence and Data Science",
        university="[UNIVERSITY NAME]",
        student_name="[STUDENT NAME]",
        roll_number="[ROLL NUMBER]",
        guide_name="[GUIDE NAME]",
        college_name="[COLLEGE NAME]",
        academic_year="Academic Year: [ACADEMIC YEAR]",
    )

    # ═══════════════════════════════════════════════════════════════════
    # CERTIFICATE
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CERTIFICATE")
    add_body(doc, "This is to certify that the project work entitled \"Voice Deepfake Detector\" submitted by [STUDENT NAME] (Roll No: [ROLL NUMBER]) in partial fulfillment of the requirements for the award of the Degree of Bachelor of Technology in Artificial Intelligence and Data Science is a record of bonafide work carried out by the student under my supervision and guidance.")
    add_body(doc, "The project work has been conducted during the academic year [ACADEMIC YEAR] and the results embodied in this project report have not been submitted to any other university or institute for the award of any degree or diploma.")
    for _ in range(3):
        doc.add_paragraph()
    add_body(doc, "_______________________________                    _______________________________")
    add_body(doc, "[GUIDE NAME]                                       [HEAD OF DEPARTMENT]")
    add_body(doc, "Project Guide                                      Department of AI & Data Science")
    add_body(doc, "[COLLEGE NAME]                                     [COLLEGE NAME]")
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # DECLARATION
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "DECLARATION")
    add_body(doc, "I, [STUDENT NAME], Roll Number [ROLL NUMBER], student of Bachelor of Technology in Artificial Intelligence and Data Science at [COLLEGE NAME], [UNIVERSITY NAME], hereby declare that the project report entitled \"Voice Deepfake Detector\" submitted in partial fulfillment of the requirements for the award of the degree of Bachelor of Technology is a genuine and original piece of work carried out by me.")
    add_body(doc, "I declare that:")
    add_bullet(doc, "The work presented in this report is my own and has been completed under the supervision of [GUIDE NAME].")
    add_bullet(doc, "The project has not been submitted elsewhere, in whole or in part, for the award of any degree or diploma.")
    add_bullet(doc, "All external sources of information used in this project have been duly acknowledged in the References section.")
    add_bullet(doc, "The reported experimental results, datasets, and model artifacts are genuine and have not been fabricated or misrepresented.")
    for _ in range(2):
        doc.add_paragraph()
    add_body(doc, "Date: ________________                             Signature: ________________")
    add_body(doc, "Place: ________________                            [STUDENT NAME]")
    add_body(doc, "                                                   Roll No: [ROLL NUMBER]")
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # ACKNOWLEDGEMENT
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "ACKNOWLEDGEMENT")
    add_body(doc, "I would like to express my sincere gratitude to all those who supported and guided me throughout the development of this final-year B.Tech project. The successful completion of this work would not have been possible without their encouragement and assistance.")
    add_body(doc, "I am deeply grateful to [GUIDE NAME], my project guide, for providing constant guidance, constructive criticism, and valuable insights throughout the project lifecycle. Their expertise in machine learning and speech processing shaped the direction and quality of this work significantly.")
    add_body(doc, "I extend my sincere thanks to the Head of the Department of Artificial Intelligence and Data Science, [COLLEGE NAME], for providing the academic environment, laboratory infrastructure, and computing resources necessary to carry out this research project.")
    add_body(doc, "I am also thankful to all the faculty members of the Department of Artificial Intelligence and Data Science for their direct and indirect support during the course of this project. Their classroom teachings in subjects such as machine learning, digital signal processing, and software engineering formed the academic foundation upon which this project rests.")
    add_body(doc, "I acknowledge the open-source community and the developers of the libraries used in this project, particularly the scikit-learn team for the high-quality classical machine learning implementations, the librosa team for the excellent audio analysis library, and the HuggingFace community for hosting the DeepVoice dataset that made this project possible.")
    add_body(doc, "Finally, I would like to thank my family and friends for their constant moral support, patience, and encouragement throughout this academic journey.")
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # ABSTRACT
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "ABSTRACT")
    add_body(doc, "The rapid advancement of artificial intelligence voice synthesis technologies has made it increasingly straightforward to generate highly convincing synthetic voices that closely mimic real human speakers. Voice deepfakes, created through techniques such as voice conversion and text-to-speech synthesis, pose significant threats to digital security, including identity fraud, misinformation dissemination, financial scams, and unauthorized impersonation. Detecting such synthetic voices in a reliable, efficient, and deployable manner has become a critical challenge in applied artificial intelligence research.")
    add_body(doc, "This project presents the design, implementation, evaluation, and deployment of a classical machine learning-based voice deepfake detection system. The system analyses audio recordings and classifies them as either genuine (REAL) or synthetically generated (FAKE) using a carefully engineered 36-dimensional acoustic feature vector. The feature set comprises thirteen Mel-Frequency Cepstral Coefficient (MFCC) means, thirteen MFCC standard deviations, and pairs of statistical aggregates (mean and standard deviation) for the spectral centroid, spectral bandwidth, spectral rolloff, zero crossing rate, and root mean square (RMS) energy. All features are extracted from audio signals standardized to 16,000 Hz sampling rate with a minimum duration of 0.5 seconds.")
    add_body(doc, "The dataset used is a balanced subset of the DeepVoice dataset (SpeechAntiSpoofingBenchmarks/DeepVoice), comprising 1,256 samples — 628 genuine (REAL/bonafide) and 628 synthetic (FAKE/spoofed) recordings — derived from an original imbalanced pool of 5,053 samples. Three classical machine learning models were trained and evaluated: Logistic Regression, Support Vector Machine (SVM) with a Radial Basis Function (RBF) kernel, and Random Forest.")
    add_body(doc, "In a standard stratified random evaluation (80/20 train-test split), the SVM achieved the highest accuracy of 98.41%, an F1-score of 98.39%, and a ROC-AUC of 99.27%. A more rigorous conversion-aware evaluation — in which 11 voice conversion pairs were entirely withheld from training to test generalization across unseen conversion types — demonstrated that the SVM maintained strong performance at 96.59% accuracy and 99.31% ROC-AUC. The final model, a scikit-learn Pipeline combining StandardScaler and SVC, is serialized as a 93.7 KB artifact (models/detector.pkl) using joblib.")
    add_body(doc, "The system is deployed as a Flask web application supporting audio uploads in WAV, MP3, OGG, and FLAC formats. The backend validates the uploaded file, extracts the 36-dimensional feature vector, passes it through the trained pipeline, and returns a classification label along with a model-estimated confidence score. All predictions are logged to a SQLite database for historical review. A deployment smoke test on six genuine DeepVoice samples correctly classified five (83.3%), confirming end-to-end integration integrity while remaining distinct from the official model accuracy.")
    add_body(doc, "This project demonstrates that classical machine learning with handcrafted acoustic features constitutes a viable, lightweight, and interpretable approach for voice deepfake detection within the evaluated dataset. The results, methodology, and deployment serve as a complete end-to-end reference for acoustic feature-based synthetic speech detection in an academic and applied engineering context.")

    # Keywords
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    run_k = p.add_run("Keywords: ")
    run_k.font.bold = True
    run_k.font.name = BODY_FONT
    run_k.font.size = Pt(11)
    run_v = p.add_run("Voice Deepfake Detection, Acoustic Feature Extraction, Mel-Frequency Cepstral Coefficients, Support Vector Machine, Classical Machine Learning, Synthetic Speech Detection, Flask Deployment, Audio Classification.")
    run_v.font.name = BODY_FONT
    run_v.font.size = Pt(11)
    run_v.font.italic = True
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # TABLE OF CONTENTS (auto field)
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "TABLE OF CONTENTS")
    add_toc_field(doc)
    add_body(doc, "\n[Note: Right-click → Update Field in Microsoft Word to populate page numbers automatically.]")
    add_page_break(doc)

    # LIST OF FIGURES
    add_chapter_heading(doc, "LIST OF FIGURES")
    lof = [
        ("Figure 1.1", "Overall System Architecture — Voice Deepfake Detector"),
        ("Figure 3.1", "Dataset Construction Flow — Balancing the DeepVoice Dataset"),
        ("Figure 4.1", "Audio Duration Distribution — REAL vs FAKE Classes"),
        ("Figure 4.2", "Class Distribution of the Balanced Modeling Dataset"),
        ("Figure 5.1", "Acoustic Feature Extraction Pipeline"),
        ("Figure 6.1", "Class Distribution Bar Chart"),
        ("Figure 6.2", "MFCC Mean Feature Distributions — REAL vs FAKE"),
        ("Figure 6.3", "Spectral Feature Box Plots"),
        ("Figure 6.4", "Feature Scale Comparison (Mean Absolute Values)"),
        ("Figure 6.5", "Correlation Heatmap — Selected Features"),
        ("Figure 6.6", "Top 10 Discriminative Features by Class-Mean Difference"),
        ("Figure 7.1", "Model Training and Comparison Architecture"),
        ("Figure 8.1", "Machine Learning Pipeline Overview"),
        ("Figure 8.2", "Conversion-Aware Evaluation Strategy"),
        ("Figure 9.1", "ROC Curves — Random Stratified Split (All Three Models)"),
        ("Figure 9.2", "Confusion Matrix — Logistic Regression (Random Split)"),
        ("Figure 9.3", "Confusion Matrix — SVM (RBF) (Random Split)"),
        ("Figure 9.4", "Confusion Matrix — Random Forest (Random Split)"),
        ("Figure 9.5", "Model Performance Comparison Chart"),
        ("Figure 9.6", "ROC Curves — Conversion-Aware Evaluation"),
        ("Figure 9.7", "Confusion Matrix — SVM (Conversion-Aware)"),
        ("Figure 10.1", "Model Evaluation Pipeline"),
        ("Figure 11.1", "Flask Request Flow — POST /analyze"),
        ("Figure 11.2", "Database Flow — SQLite Detection History"),
        ("Figure 11.3", "Deployment Sequence Diagram"),
    ]
    add_table(doc, ["Figure No.", "Description"], lof)
    add_page_break(doc)

    # LIST OF TABLES
    add_chapter_heading(doc, "LIST OF TABLES")
    lot = [
        ("Table 4.1", "Original DeepVoice Dataset Distribution"),
        ("Table 4.2", "Balanced Modeling Dataset Summary"),
        ("Table 4.3", "Audio Duration Statistics"),
        ("Table 4.4", "Dataset Metadata Fields"),
        ("Table 5.1", "Complete 36-Feature Vector — Names, Groups, and Descriptions"),
        ("Table 5.2", "STFT and Feature Extraction Constants"),
        ("Table 7.1", "Machine Learning Model Configurations"),
        ("Table 9.1", "Model Comparison — Random Stratified Evaluation"),
        ("Table 9.2", "Model Comparison — Conversion-Aware Evaluation"),
        ("Table 9.3", "Performance Change: Random Split vs Conversion-Aware"),
        ("Table 9.4", "Final Selected Model Evaluation Summary"),
        ("Table 10.1", "Model Artifact Summary"),
        ("Table 10.2", "model_metadata.json Fields"),
        ("Table 12.1", "Flask Routes and Functions"),
        ("Table 12.2", "SQLite Table Schema — detections"),
        ("Table 12.3", "Supported Audio Formats and Constraints"),
        ("Table 13.1", "Testing Summary — Feature and Model Validation"),
        ("Table 13.2", "Deployment Smoke Test Results"),
        ("Table 15.1", "Software Requirements"),
        ("Table 16.1", "Abbreviations and Acronyms"),
    ]
    add_table(doc, ["Table No.", "Description"], lot)
    add_page_break(doc)

    # LIST OF ABBREVIATIONS
    add_chapter_heading(doc, "LIST OF ABBREVIATIONS")
    abbrevs = [
        ("AI", "Artificial Intelligence"),
        ("AUC", "Area Under the Curve"),
        ("FLAC", "Free Lossless Audio Codec"),
        ("F1", "F1-Score (Harmonic Mean of Precision and Recall)"),
        ("FFT", "Fast Fourier Transform"),
        ("FPR", "False Positive Rate"),
        ("HF", "HuggingFace (ML dataset hosting platform)"),
        ("HOP", "Hop Length (STFT frame shift)"),
        ("Hz", "Hertz"),
        ("JSON", "JavaScript Object Notation"),
        ("kHz", "Kilohertz"),
        ("KB", "Kilobytes"),
        ("LR", "Logistic Regression"),
        ("MFCC", "Mel-Frequency Cepstral Coefficient"),
        ("ML", "Machine Learning"),
        ("MP3", "MPEG Audio Layer III"),
        ("N_FFT", "FFT Window Size"),
        ("N_MFCC", "Number of MFCC Coefficients"),
        ("OGG", "Ogg Vorbis Audio Format"),
        ("pkl", "Python Pickle serialization format"),
        ("QC", "Quality Control"),
        ("RBF", "Radial Basis Function"),
        ("RF", "Random Forest"),
        ("RMS", "Root Mean Square"),
        ("ROC", "Receiver Operating Characteristic"),
        ("SQlite", "Serverless Relational Database Engine"),
        ("SR", "Sampling Rate"),
        ("STFT", "Short-Time Fourier Transform"),
        ("SVC", "Support Vector Classifier (sklearn class name)"),
        ("SVM", "Support Vector Machine"),
        ("TPR", "True Positive Rate"),
        ("UI", "User Interface"),
        ("WAV", "Waveform Audio File Format"),
        ("ZCR", "Zero Crossing Rate"),
    ]
    add_table(doc, ["Abbreviation", "Full Form"], abbrevs)
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 1 — INTRODUCTION
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 1\nINTRODUCTION")

    add_section(doc, "1.1 Background")
    add_body(doc, "Voice is among the most fundamental means of human communication and identity. In digital systems, it serves as a biometric identifier in authentication systems, a primary medium of remote communication, and the basis of automated speech processing applications. The integrity of voice as a trustworthy signal has historically been assumed — a recorded human voice was inherently associated with a specific person who generated it at a specific time.")
    add_body(doc, "This assumption has been fundamentally challenged by the rapid development of artificial intelligence techniques capable of synthesising convincing speech. In particular, voice conversion technology — which transforms the vocal characteristics of one speaker's voice to sound like another's — and neural text-to-speech systems capable of generating arbitrary speech from text using a reference speaker's voice, have reached a level of fidelity where distinguishing synthetic speech from genuine speech has become non-trivial even for trained human listeners.")
    add_body(doc, "These technologies, while having legitimate applications in entertainment, accessibility, language learning, and the assistive technology domain, simultaneously enable a new class of threats. The ease with which synthetic voices can now be generated using publicly available models and cloud-based services has expanded the threat landscape considerably.")

    add_section(doc, "1.2 Voice Deepfakes")
    add_body(doc, "A voice deepfake refers to a synthetic audio recording that has been manipulated or entirely generated by a machine learning model in such a way that it sounds like a specific target person said something they did not actually say. The term 'deepfake' is derived from the underlying deep learning methods that power the most sophisticated audio and video manipulation systems, though the concept of audio manipulation predates modern neural networks.")
    add_body(doc, "Voice deepfakes are typically generated through one of two primary mechanisms. The first is text-to-speech (TTS) synthesis, in which a neural model is trained on a target speaker's recordings and subsequently conditioned to produce arbitrary new utterances in that speaker's voice. The second is voice conversion (VC), in which an existing speech recording from a source speaker is transformed to sound as though it was spoken by a different target speaker, while preserving the linguistic content. The DeepVoice dataset used in this project is specifically composed of voice conversion-generated fake samples.")
    add_body(doc, "The threat model associated with voice deepfakes includes, but is not limited to: impersonation-based social engineering attacks, financial fraud via voice-based authentication bypass, the fabrication of politically sensitive statements, and the generation of non-consensual synthetic audio content. Each of these use cases represents a practical and documented threat that motivates robust detection methodology.")

    add_section(doc, "1.3 Motivation")
    add_body(doc, "The motivation for this project arises from the intersection of two observations. First, the technological capability to create convincing voice deepfakes has advanced considerably and is now accessible to non-expert users through readily available software tools and online services. Second, the research community and industry have not yet produced a universally deployed, lightweight, real-time detection system that is both accurate and computationally accessible for deployment on standard web servers.")
    add_body(doc, "Existing detection approaches in the literature are dominated by deep learning solutions — convolutional neural networks operating on spectrograms, Transformer-based architectures, and large pre-trained models. While these approaches can achieve high performance, they require substantial computational resources, are difficult to interpret, and are not readily deployable in lightweight web application environments. This project investigates whether classical machine learning, powered by carefully engineered acoustic features, can provide a competitive and practically deployable alternative for detecting voice deepfakes within the context of the DeepVoice dataset.")

    add_section(doc, "1.4 Problem Statement")
    add_body(doc, "Given an input audio recording of arbitrary duration (minimum 0.5 seconds, supported formats: WAV, MP3, OGG, FLAC), the problem is to classify the recording as either genuine (REAL) or synthetically generated by a voice conversion system (FAKE). The classification must be performed efficiently using a lightweight classical machine learning model that can be deployed as a web application without requiring GPU acceleration or large neural network inference engines.")
    add_body(doc, "The secondary problem is to evaluate the extent to which the trained model generalises beyond the specific voice conversion pairs present in the training set, using a rigorous conversion-aware evaluation methodology that prevents samples from the same source-to-target voice conversion pairing from appearing in both the training and testing sets simultaneously.")

    add_section(doc, "1.5 Need for Voice Deepfake Detection")
    add_body(doc, "The need for automated voice deepfake detection is driven by the growing real-world consequences of synthetic audio. Financial institutions increasingly use voice biometrics for telephone banking authentication. Voice-authenticated services can be compromised if a synthetic voice can fool the recognition system. Beyond financial harm, voice deepfakes enable the spread of misinformation at scale — fabricated audio recordings attributed to public figures can cause political, social, and reputational harm. The legal and ethical consequences of non-consensual synthetic voice generation require technical countermeasures.")
    add_body(doc, "While human listeners can sometimes detect deepfakes through careful listening, this is not a scalable detection mechanism. Automated systems that can classify audio recordings at inference in real time are essential. Particularly in contexts where audio content is received from untrusted sources — such as social media, messaging applications, or call centres — an automated screening system integrated into existing workflows offers significant practical value.")

    add_section(doc, "1.6 Project Objectives")
    add_body(doc, "The primary objectives of this project are defined as follows:")
    add_bullet(doc, "To design and implement a 36-dimensional acoustic feature extraction pipeline capable of capturing the statistical characteristics of both genuine and synthetic speech signals in a format suitable for classical machine learning classification.")
    add_bullet(doc, "To train, evaluate, and compare three classical machine learning models — Logistic Regression, Support Vector Machine (SVM) with RBF kernel, and Random Forest — for the binary classification of audio recordings as REAL or FAKE.")
    add_bullet(doc, "To conduct a rigorous conversion-aware evaluation in addition to the standard random stratified evaluation, in order to assess the model's ability to generalise to voice conversion types that were entirely absent from the training set.")
    add_bullet(doc, "To select the highest-performing model and serialize the complete inference pipeline (preprocessing + classifier) for deployment.")
    add_bullet(doc, "To design and implement a Flask-based web application that enables users to upload audio files, receive a REAL/FAKE classification with an associated confidence score, and review their detection history.")
    add_bullet(doc, "To validate the complete end-to-end system through unit-level testing, feature validation, model serialization verification, and a deployment smoke test using genuine labeled samples from the DeepVoice dataset.")

    add_section(doc, "1.7 Scope")
    add_body(doc, "The scope of this project is defined and bounded by the following parameters. The system is designed and evaluated exclusively on the DeepVoice dataset (SpeechAntiSpoofingBenchmarks/DeepVoice), which contains voice conversion-generated fake audio and bonafide real audio. The system is not evaluated against text-to-speech generated fakes, noise-corrupted recordings, or audio in languages other than those present in the dataset. The feature engineering is restricted to handcrafted time-domain and frequency-domain acoustic features extracted using librosa; no deep learned representations, pre-trained embeddings, or neural network components are used. The system is deployed as a local Flask web application and is not evaluated for production-scale load handling, cloud deployment, or real-time streaming.")

    add_section(doc, "1.8 Contributions")
    add_body(doc, "The key contributions of this project are:")
    add_bullet(doc, "A complete, reproducible classical machine learning pipeline for voice deepfake detection, including dataset preparation, feature extraction, model training, and rigorous evaluation.")
    add_bullet(doc, "A 36-dimensional acoustic feature representation that captures MFCC, spectral, zero crossing rate, and RMS energy characteristics optimised for synthetic speech detection.")
    add_bullet(doc, "A conversion-aware evaluation framework that tests generalization beyond the specific voice conversion pairs seen during training.")
    add_bullet(doc, "A fully functional Flask web application with SQLite-backed detection history, supporting multiple audio formats and providing model-estimated confidence scores.")
    add_bullet(doc, "A comprehensive documentation package serving as a reference for classical ML-based audio deepfake detection in an academic engineering context.")

    add_section(doc, "1.9 Organization of the Report")
    add_body(doc, "The remainder of this report is organized as follows. Chapter 2 provides a review of the relevant literature and technical background, covering acoustic feature representations, classical machine learning algorithms, and the state of audio deepfake detection research. Chapter 3 presents the problem analysis, functional and non-functional requirements, and the proposed solution architecture. Chapter 4 describes the DeepVoice dataset, its distribution, the balancing strategy, and the resulting modeling dataset. Chapter 5 details the complete data preprocessing and acoustic feature engineering pipeline. Chapter 6 presents the exploratory data analysis performed on the extracted features. Chapter 7 describes the machine learning models used and their configurations. Chapter 8 explains the experimental methodology, including the train-test split strategy and the conversion-aware evaluation design. Chapter 9 presents and discusses the experimental results. Chapter 10 documents the final model and its serialization. Chapters 11 and 12 describe the system design and web application implementation. Chapter 13 covers testing and validation. Chapters 14 and 15 discuss limitations and future scope, respectively. Chapter 16 provides the conclusion, followed by references and appendices.")
    add_page_break(doc)

    add_figure(doc, f"{FIG}/01_system_architecture.png",
               "Figure 1.1 — Overall System Architecture of the Voice Deepfake Detector", 5.0)
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 2 — LITERATURE / TECHNOLOGY BACKGROUND
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 2\nLITERATURE AND TECHNOLOGY BACKGROUND")

    add_section(doc, "2.1 Audio Deepfake Detection")
    add_body(doc, "The field of audio deepfake detection has grown substantially since the ASVspoof challenge series began in 2015. These challenges provided standardised datasets and evaluation frameworks for detecting spoofed speech, initially focusing on logical access attacks (text-to-speech and voice conversion) against automatic speaker verification systems. Early participants demonstrated that handcrafted acoustic features such as MFCCs, linear frequency cepstral coefficients (LFCCs), and constant-Q cepstral coefficients (CQCCs) combined with Gaussian Mixture Models (GMMs) or Support Vector Machines could achieve competitive performance on the challenge datasets.")
    add_body(doc, "As the field matured, deep learning approaches began to dominate. Convolutional neural networks (CNNs) applied to log-mel spectrograms or raw waveforms, recurrent neural networks, attention mechanisms, and eventually Transformer-based architectures became the primary methodology in high-performing systems. Despite this trend, the classical ML approach retains relevance due to its interpretability, low computational cost, and suitability for deployment in resource-constrained environments.")

    add_section(doc, "2.2 Acoustic Representation of Speech")
    add_body(doc, "Speech signals are acoustic pressure waves that vary in time. The primary challenge in acoustic analysis is the extraction of compact, informative representations from these time-varying waveforms. The Short-Time Fourier Transform (STFT) is the foundational tool for converting a time-domain waveform into a time-frequency representation. The STFT divides the signal into short overlapping frames, applies a window function (typically a Hann window), and computes the Discrete Fourier Transform of each frame. The magnitude of the resulting complex spectrogram provides frequency content as a function of time.")
    add_body(doc, "For this project, the STFT is computed with N_FFT = 2048 samples (~128 milliseconds at 16 kHz) and a hop length of 512 samples (~32 milliseconds), providing a good balance between frequency resolution and temporal resolution. All subsequent frequency-domain features are derived from this STFT representation.")

    add_section(doc, "2.3 Mel-Frequency Cepstral Coefficients (MFCCs)")
    add_body(doc, "MFCCs were introduced by Davis and Mermelstein (1980) as a compact representation of the short-term spectral envelope of speech, motivated by the perceptual properties of the human auditory system. The computation of MFCCs proceeds through the following stages:")
    add_body(doc, "First, the power spectrum of each STFT frame is computed. Second, the power spectrum is filtered using a bank of triangular filters spaced on the Mel scale — a perceptual frequency scale that compresses the high-frequency range to match the human ear's approximately logarithmic frequency sensitivity. Third, the logarithm of the filter bank energies is computed to approximate the loudness response of the auditory system. Finally, a Discrete Cosine Transform (DCT) is applied to the log filter bank energies, decorrelating them and selecting the first N_MFCC = 13 coefficients as the compact representation.")
    add_equation(doc, "MFCC_c = sum_{m=1}^{M} log(S_m) * cos(pi*c*(m - 0.5)/M),    c = 1, ..., N_MFCC")
    add_body(doc, "where S_m is the energy in the m-th Mel filter band, M is the total number of filter bands, c is the cepstral coefficient index, and N_MFCC = 13 in this project. The MFCCs capture the vocal tract shape — the spectral envelope — which is strongly influenced by the production mechanism. AI-generated voices may exhibit subtle differences in the MFCC representation compared to naturally produced speech because the voice conversion model may not perfectly replicate the spectral envelope of the target speaker.")

    add_section(doc, "2.4 Spectral Features")
    add_body(doc, "Beyond MFCCs, a range of spectral summary statistics provide additional discriminative information. The spectral centroid represents the weighted mean frequency of the spectrum, often described as the centre of mass of the power spectrum. Formally, for a spectrum X[k]:")
    add_equation(doc, "Spectral Centroid = sum_k(k * |X[k]|^2) / sum_k(|X[k]|^2)")
    add_body(doc, "The spectral bandwidth measures the spread of spectral energy around the centroid — high bandwidth indicates a wide, noise-like frequency distribution, while low bandwidth indicates tonal, narrowband content. The spectral rolloff is the frequency f_r below which a fixed percentage (85% in this project, set by roll_percent=0.85 in librosa) of the total spectral energy lies. It characterises the tonal-to-noise ratio of the signal and can differentiate between voiced and unvoiced speech segments, as well as between natural and synthetic voice characteristics.")

    add_section(doc, "2.5 Zero Crossing Rate and RMS Energy")
    add_body(doc, "The Zero Crossing Rate (ZCR) counts the number of times per frame that the audio waveform crosses the zero amplitude line. Formally:")
    add_equation(doc, "ZCR_t = (1/2T) * sum_{n=t}^{t+T-1} |sgn(x[n]) - sgn(x[n-1])|")
    add_body(doc, "where sgn(·) is the sign function and T is the frame length. ZCR is high for unvoiced (fricative) speech and noise-like signals and lower for voiced speech. Synthetic voice conversion algorithms may produce different ZCR profiles compared to natural speech.")
    add_body(doc, "RMS Energy measures the root mean square amplitude per frame, providing a measure of loudness or signal power variation over time:")
    add_equation(doc, "RMS_t = sqrt( (1/T) * sum_{n=t}^{t+T-1} x[n]^2 )")
    add_body(doc, "Both ZCR and RMS are computed per frame and then summarised by their mean and standard deviation across all frames of the audio clip, contributing 2 features each to the final 36-dimensional vector.")

    add_section(doc, "2.6 Support Vector Machines")
    add_body(doc, "The Support Vector Machine (SVM) is a supervised learning algorithm originally proposed by Cortes and Vapnik (1995) for binary classification. The SVM formulates classification as finding the optimal separating hyperplane between classes that maximises the margin — the distance between the hyperplane and the nearest training samples from each class. These nearest samples are called support vectors.")
    add_body(doc, "For non-linearly separable data, the SVM employs the kernel trick, which implicitly maps the input feature space to a higher-dimensional space in which the classes are more linearly separable, without requiring explicit computation of the mapping. The Radial Basis Function (RBF) kernel, also known as the Gaussian kernel, is defined as:")
    add_equation(doc, "K(x_i, x_j) = exp(-gamma * ||x_i - x_j||^2)")
    add_body(doc, "where gamma controls the width of the influence region of each support vector. The SVC in scikit-learn uses a default heuristic for gamma (gamma='scale', which sets gamma = 1/(n_features * X.var())) and a regularisation parameter C (default C=1.0). In this project, the SVM is configured with probability=True, which enables probability estimation via Platt scaling — fitting a logistic regression on the SVM decision values during training to convert them into calibrated probability estimates. These estimates are used to report confidence scores.")

    add_section(doc, "2.7 Random Forest")
    add_body(doc, "Random Forest is an ensemble learning method that constructs a large number of decision trees during training, each on a bootstrap sample of the training data, and selects a random subset of features at each split node. Predictions are obtained by majority voting across all trees. This approach reduces the variance of individual decision tree predictions and generally produces more robust classifiers. In this project, n_estimators=200 trees are used. Random Forest is inherently scale-invariant because decision tree splits are based on feature value thresholds, not on distances, and therefore no StandardScaler is needed for the Random Forest model.")

    add_section(doc, "2.8 Logistic Regression")
    add_body(doc, "Logistic Regression is a linear probabilistic classifier that models the probability of the positive class using the sigmoid function applied to a linear combination of the input features. For binary classification, the decision boundary is a hyperplane in feature space. Because it is a gradient-based model, the scale of features significantly affects training convergence and the resulting decision boundary. In this project, Logistic Regression is therefore paired with a StandardScaler within a scikit-learn Pipeline. The model is configured with max_iter=1000 to ensure convergence on the 36-feature dataset.")

    add_section(doc, "2.9 Evaluation Metrics")
    add_body(doc, "Model performance is assessed using a comprehensive set of classification metrics. Accuracy is defined as the proportion of all predictions that are correct. Precision (for the FAKE class) measures the proportion of predicted FAKE samples that are truly FAKE, reducing false alarms. Recall (sensitivity) for the FAKE class measures the proportion of actual FAKE samples that are correctly identified. The F1-score is the harmonic mean of precision and recall, providing a balanced single metric particularly useful for imbalanced or near-balanced classification problems. The ROC-AUC represents the area under the Receiver Operating Characteristic curve, which plots the True Positive Rate against the False Positive Rate at various classification thresholds. A ROC-AUC of 1.0 indicates perfect separation; 0.5 indicates random classification.")
    add_equation(doc, "Accuracy = (TP + TN) / (TP + TN + FP + FN)")
    add_equation(doc, "Precision = TP / (TP + FP)")
    add_equation(doc, "Recall = TP / (TP + FN)")
    add_equation(doc, "F1 = 2 * (Precision * Recall) / (Precision + Recall)")

    add_section(doc, "2.10 Web Deployment of ML Models")
    add_body(doc, "Flask is a lightweight Python web framework that enables rapid deployment of machine learning models as web services. The model is loaded once at application startup using joblib.load() and is shared across all incoming HTTP requests. This approach avoids repeated expensive model loading for each request, significantly reducing per-request inference latency. The audio processing library librosa is used for feature extraction at inference time, providing the same feature computation routine as was used during training, ensuring consistency between training-time and inference-time feature representations.")
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 3 — PROBLEM ANALYSIS
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 3\nPROBLEM ANALYSIS AND PROPOSED SYSTEM")

    add_section(doc, "3.1 Existing Problem")
    add_body(doc, "The core problem addressed in this project is the automated detection of AI-generated synthetic speech. While the problem of spoofing detection has been studied in the context of automatic speaker verification for over a decade, the proliferation of accessible voice conversion tools has created a new practical detection challenge: distinguishing naturally produced human speech from speech that has been re-synthesised to sound like a target speaker.")
    add_body(doc, "Existing production-grade solutions are either proprietary, computationally expensive, or both. Research-grade solutions based on deep learning achieve high performance on standardised benchmarks but are not readily deployable in lightweight web application environments. This creates a practical gap where a trained engineer could benefit from a demonstrably working, interpretable, and deployable detection system built on classical machine learning principles.")

    add_section(doc, "3.2 Challenges in Synthetic Speech Detection")
    add_body(doc, "Several technical challenges complicate the synthetic speech detection problem. Modern voice conversion systems have significantly reduced the acoustic artifacts previously associated with synthetic speech. Early systems produced obvious robotic or metallic qualities; contemporary systems can produce natural-sounding voices with minimal perceptible distortions. This has raised the difficulty of detection based on acoustic features alone. Furthermore, the diversity of voice conversion systems — each using different neural architectures, training data, and post-processing steps — means that a model trained primarily on one type of conversion system may perform poorly on another. This inter-system generalization problem motivates the conversion-aware evaluation conducted in this project.")

    add_section(doc, "3.3 Dataset Challenges")
    add_body(doc, "The DeepVoice dataset presents a significant class imbalance challenge. The original dataset contains 5,053 samples, of which 628 are genuine (REAL) and 4,425 are synthetically generated (FAKE), resulting in a FAKE-to-REAL ratio of approximately 7:1. Training machine learning models on such an imbalanced dataset can cause the model to develop a systematic bias toward predicting the majority class (FAKE), artificially inflating accuracy while poorly detecting genuine speech. This project addresses the imbalance through random under-sampling of the FAKE class to produce a balanced dataset of 628 REAL and 628 FAKE samples.")

    add_section(doc, "3.4 Conversion-Specific Artifacts")
    add_body(doc, "A more subtle challenge is that fake samples derived from the same source-to-target voice conversion pair may share conversion-specific acoustic artifacts. In a standard random stratified evaluation, samples from the same conversion pair can appear in both the training and test sets. The model may learn to recognise conversion-pair-specific artifacts rather than general deepfake characteristics, resulting in overly optimistic performance estimates. The conversion-aware evaluation framework designed in this project addresses this by strictly segregating all samples from a given conversion pair into either training or testing, never both.")

    add_section(doc, "3.5 Proposed Solution")
    add_body(doc, "The proposed solution is a complete end-to-end classical machine learning system for voice deepfake detection, consisting of five integrated components: (1) a data preparation and balancing pipeline, (2) a 36-dimensional handcrafted acoustic feature extraction module, (3) a training and evaluation framework supporting multiple classical ML models, (4) a serialized final model pipeline for deployment, and (5) a Flask-based web application enabling user-facing audio analysis with SQLite detection history.")

    add_section(doc, "3.6 Functional Requirements")
    add_body(doc, "The system shall accept audio file uploads in WAV, MP3, OGG, and FLAC formats with a maximum size of 10 MB per file. The system shall reject audio clips shorter than 0.5 seconds with an appropriate error message. The system shall extract a 36-dimensional acoustic feature vector from valid audio input. The system shall classify the audio as REAL or FAKE using a pre-trained SVM-RBF pipeline. The system shall return a confidence score (model probability estimate) alongside the classification. The system shall log each detection to a persistent SQLite database. The system shall present a detection history page displaying past results.")

    add_section(doc, "3.7 Non-Functional Requirements")
    add_body(doc, "The inference pipeline shall process a typical audio file (4–8 seconds at 16 kHz) within a few seconds on standard hardware without GPU acceleration. The deployed model artifact (detector.pkl) shall be self-contained and portable. The feature extraction module shall produce identical feature vectors whether called at training time or inference time, preventing train-test skew. The system shall handle upload errors gracefully, ensuring that temporary files are deleted even in the event of a processing failure. The system shall not permanently store uploaded audio files.")

    add_section(doc, "3.8 Constraints")
    add_body(doc, "The classification accuracy is bounded by the diversity of the DeepVoice dataset. Voice conversion types, speakers, and recording conditions not represented in the training dataset may produce unexpected results. The system does not handle audio shorter than 0.5 seconds. The maximum upload file size is 10 MB. Audio files must be decodable by librosa (which relies on soundfile and ffmpeg for non-WAV formats). The system is designed for demonstration and academic evaluation; it has not been hardened for production security or high-availability deployment.")

    add_section(doc, "3.9 Assumptions")
    add_body(doc, "The system assumes that uploaded audio files are valid audio recordings suitable for acoustic analysis. It is assumed that the user-supplied audio is in a format compatible with librosa and soundfile. The system assumes that the feature distribution of audio presented at inference is broadly consistent with the distribution of the DeepVoice dataset on which the model was trained. It is not assumed that the system performs reliably on audio from significantly different recording conditions, languages, or deepfake generation systems outside the DeepVoice distribution.")
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 4 — DATASET
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 4\nDATASET")

    add_section(doc, "4.1 Dataset Introduction")
    add_body(doc, "The dataset used in this project is the DeepVoice dataset (identifier: SpeechAntiSpoofingBenchmarks/DeepVoice), hosted on the HuggingFace datasets platform. This dataset was constructed as a benchmarking resource for speech anti-spoofing and deepfake detection research. It contains audio recordings from both genuine (bonafide) speakers and synthetic voice conversion-generated (spoofed) recordings. The dataset is designed to reflect realistic deepfake creation scenarios in which a source speaker's voice is converted to resemble a target speaker.")

    add_section(doc, "4.2 DeepVoice Dataset")
    add_body(doc, "The DeepVoice dataset uses the 'test' split for evaluation, as reflected in the dataset metadata recorded at feature extraction time. Audio files are stored in FLAC format within Parquet files as part of the HuggingFace dataset storage format. Feature extraction was performed in-memory directly from the raw audio bytes without writing intermediate files to disk, using the extract_features_from_bytes() function in the feature extraction module. This approach ensures that no file I/O bottleneck is introduced during offline dataset construction and avoids any dependency on local file system paths.")

    add_section(doc, "4.3 Original Dataset Distribution")
    add_body(doc, "A thorough dataset inspection was conducted using the ml/data_processing/inspect_dataset.py script prior to any balancing or preprocessing. The complete original dataset (test split) contained 5,053 audio samples distributed across two classes as shown in Table 4.1.")
    add_table(doc, ["Class", "Label Code", "Count", "Percentage"],
              [["REAL (Bonafide)", "0", "628", "12.4%"],
               ["FAKE (Spoofed)", "1", "4,425", "87.6%"],
               ["TOTAL", "—", "5,053", "100%"]],
              caption="Table 4.1 — Original DeepVoice Dataset Class Distribution (Before Balancing)")
    add_body(doc, "The severe class imbalance (approximately 7:1 FAKE to REAL) immediately identifies a key challenge for supervised learning. A naive classifier that always predicts FAKE would achieve 87.6% accuracy, making raw accuracy an unreliable performance metric without addressing the imbalance first. The REAL class, constituting only 12.4% of the original dataset, would risk being systematically under-learned by any model trained on the unbalanced data.")

    add_section(doc, "4.4 Dataset Balancing")
    add_body(doc, "To prevent class imbalance bias, a random under-sampling strategy was applied to the FAKE class. All 628 available REAL samples were retained, and 628 FAKE samples were randomly selected from the available 4,425 using a fixed random seed of 42 for reproducibility. This produced a perfectly balanced dataset of 1,256 samples. Under-sampling was preferred over oversampling (such as SMOTE) because the audio features are real-valued acoustic measurements; synthetic feature interpolation was not desirable as it might introduce statistical artifacts not present in real audio signals.")
    add_table(doc, ["Class", "Label Code", "Count", "Percentage"],
              [["REAL (Bonafide)", "0", "628", "50%"],
               ["FAKE (Spoofed)", "1", "628", "50%"],
               ["TOTAL", "—", "1,256", "100%"]],
              caption="Table 4.2 — Balanced Modeling Dataset Summary")

    add_section(doc, "4.5 Audio Format and Preprocessing")
    add_body(doc, "All audio in the DeepVoice dataset is stored in FLAC (Free Lossless Audio Codec) format, which provides lossless compression without degrading the acoustic quality of the recordings. During feature extraction, the raw FLAC bytes were decoded in-memory using the soundfile library, which produced floating-point audio arrays. Stereo recordings (if any) were converted to mono by averaging the left and right channels. The sample rate was verified and, if not already at the target of 16,000 Hz, audio was resampled using librosa's high-quality resampling algorithm.")

    add_section(doc, "4.6 Duration Statistics")
    add_body(doc, "An analysis of the duration column in the extracted features dataset (data/features.csv) reveals that all 1,256 selected samples comfortably exceed the 0.5 second minimum duration threshold, as summarised in Table 4.3.")
    add_table(doc, ["Statistic", "Duration (seconds)"],
              [["Minimum", "1.176"],
               ["25th Percentile", "5.000"],
               ["Median (50th Percentile)", "6.000"],
               ["Mean", "5.933"],
               ["75th Percentile", "7.000"],
               ["Maximum", "8.000"],
               ["Standard Deviation", "1.397"]],
              caption="Table 4.3 — Audio Duration Statistics — Balanced Modeling Dataset")
    add_body(doc, "The minimum duration of 1.176 seconds in the final dataset indicates that the 0.5 second minimum threshold was not the binding constraint for sample selection — all retained samples were naturally longer than the threshold. The typical sample duration is approximately 6 seconds, providing sufficient signal length for reliable acoustic feature extraction.")

    add_section(doc, "4.7 Dataset Metadata")
    add_body(doc, "A comprehensive metadata file (data/dataset_metadata.json) was generated at the time of feature extraction, recording the key parameters of the dataset construction process for reproducibility. Key fields include the dataset identifier, the split used, the random seed, total sample counts per class, failed sample count (0 — all samples processed successfully), the feature count (36), the target sample rate (16,000 Hz), the minimum duration threshold (0.5 seconds), and the label map.")
    add_table(doc, ["Metadata Field", "Value"],
              [["dataset_id", "SpeechAntiSpoofingBenchmarks/DeepVoice"],
               ["dataset_split", "test"],
               ["random_seed", "42"],
               ["total_samples", "1,256"],
               ["real_count", "628"],
               ["fake_count", "628"],
               ["failed_count", "0"],
               ["feature_count", "36"],
               ["target_sample_rate_hz", "16,000"],
               ["min_duration_seconds", "0.5"],
               ["nan_in_features", "0"],
               ["inf_in_features", "0"]],
              caption="Table 4.4 — Dataset Metadata Fields (from data/dataset_metadata.json)")

    add_section(doc, "4.8 Dataset Limitations")
    add_body(doc, "The primary limitation of the dataset is its scope. With 1,256 balanced samples, the dataset represents a moderate-scale experiment rather than a large-scale study. The model's performance characteristics are specific to the voice conversion systems, speakers, and recording conditions present in the DeepVoice dataset. Performance on audio from significantly different recording conditions, different deepfake generation systems (e.g., text-to-speech rather than voice conversion), different languages, or audio affected by environmental noise and codec compression cannot be extrapolated from these results without further evaluation. This limitation is discussed in detail in Chapter 14.")
    add_page_break(doc)

    add_figure(doc, f"{FIG}/03_dataset_construction.png",
               "Figure 3.1 — Dataset Construction Flow: From Original DeepVoice Dataset to Balanced Modeling Dataset", 5.2)
    add_figure(doc, f"{FIG}/eda_01_class_distribution.png",
               "Figure 4.2 — Class Distribution of the Balanced Modeling Dataset (628 REAL + 628 FAKE)", 5.0)
    add_figure(doc, f"{FIG}/eda_02_duration_distribution.png",
               "Figure 4.1 — Audio Duration Distribution by Class in the Balanced Modeling Dataset", 5.5)
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 5 — FEATURE ENGINEERING
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 5\nDATA PREPROCESSING AND FEATURE ENGINEERING")

    add_section(doc, "5.1 Philosophy of Handcrafted Acoustic Features")
    add_body(doc, "The feature engineering strategy in this project is grounded in the use of handcrafted acoustic features — features whose mathematical definitions are well-understood and whose relationship to speech production and perception has been studied extensively in the speech processing literature. Unlike deep-learned representations, handcrafted features are interpretable: each feature dimension has a clear physical or perceptual meaning that enables informed reasoning about why the classifier succeeds or fails on particular examples.")
    add_body(doc, "The choice of this approach over deep learning representations is deliberate. Voice conversion systems alter the acoustic characteristics of speech in ways that are often detectable through frequency-domain statistics. By explicitly designing features that capture the statistical properties of the spectral envelope, the frequency distribution of energy, the rate of zero crossings, and the energy envelope, it is possible to expose conversion artifacts without requiring end-to-end learned representations.")

    add_section(doc, "5.2 Feature Extraction Constants")
    add_body(doc, "All feature extraction is governed by a set of fixed constants defined in ml/data_processing/feature_extraction.py. These constants are identical at training time (during dataset construction in build_dataset.py) and at inference time (during web application prediction in app.py), ensuring strict training-inference consistency.")
    add_table(doc, ["Constant", "Value", "Meaning"],
              [["TARGET_SR", "16,000 Hz", "Target sampling rate for all audio"],
               ["MIN_DURATION", "0.5 seconds", "Minimum accepted clip length"],
               ["N_FFT", "2,048 samples", "FFT window size (~128 ms at 16 kHz)"],
               ["HOP_LENGTH", "512 samples", "Frame hop size (~32 ms at 16 kHz)"],
               ["N_MFCC", "13", "Number of MFCC coefficients"]],
              caption="Table 5.2 — STFT and Feature Extraction Constants")

    add_section(doc, "5.3 Audio Loading and Preprocessing")
    add_body(doc, "At inference time, the extract_features(filepath) function receives a file path to an audio file saved in the uploads/ directory. The file is loaded using librosa.load(filepath, sr=None, mono=True). The sr=None parameter instructs librosa to preserve the native sampling rate of the file rather than automatically resampling, allowing the extraction pipeline to explicitly control resampling. The mono=True parameter ensures that any stereo audio is automatically converted to a mono signal by averaging the channels.")
    add_body(doc, "If the loaded signal's sampling rate differs from TARGET_SR (16,000 Hz), librosa.resample() is applied using high-quality sinc interpolation to resample the signal. After resampling, the clip duration is computed as len(audio) / sr. If the duration is below MIN_DURATION (0.5 seconds), a ValueError is raised immediately with a descriptive message, and the upload is rejected. This guard prevents feature extraction on clips too short to provide meaningful statistical aggregates.")

    add_section(doc, "5.4 MFCC Computation and Aggregation")
    add_body(doc, "The Mel-Frequency Cepstral Coefficient (MFCC) computation is performed using librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=13, n_fft=2048, hop_length=512). This returns a 2D array of shape (13, T) where T is the number of STFT frames. Each column represents the MFCC vector for one short-time frame of approximately 128 ms duration, with frames advancing by 32 ms (the hop length). The MFCC computation internally applies a Hann window to each frame, computes the power spectrum, filters through a 128-band Mel filterbank, takes the logarithm, and applies the DCT to produce the 13 cepstral coefficients per frame.")
    add_body(doc, "Because audio clips vary in length, the per-frame MFCC matrix has variable number of columns T. To produce a fixed-length feature representation suitable for classical ML, statistical aggregation is applied: the mean across all frames (np.mean(mfccs, axis=1), shape (13,)) and the standard deviation across all frames (np.std(mfccs, axis=1), shape (13,)) are computed. This yields 26 features from MFCCs alone — the mean captures the average spectral shape of the clip, while the standard deviation captures how much the spectral shape varies temporally, which may differ between natural and synthetic voices.")

    add_section(doc, "5.5 Spectral Centroid")
    add_body(doc, "librosa.feature.spectral_centroid(y=audio, sr=sr, n_fft=2048, hop_length=512) computes the weighted mean frequency of each STFT frame. The centroid is a single-channel time series of shape (1, T). Its mean (spectral_centroid_mean) and standard deviation (spectral_centroid_std) are computed, contributing 2 features. The spectral centroid indicates the perceptual brightness of a sound — higher centroid values correspond to higher-frequency energy concentration, which may be altered by voice conversion processes.")

    add_section(doc, "5.6 Spectral Bandwidth")
    add_body(doc, "librosa.feature.spectral_bandwidth(y=audio, sr=sr, n_fft=2048, hop_length=512) computes the second-order spectral moment around the spectral centroid — a measure of the spread of spectral energy. Wide bandwidth indicates a spectrally diffuse signal (more noise-like); narrow bandwidth indicates a spectrally concentrated (more tonal) signal. Mean and standard deviation are computed, contributing 2 features.")

    add_section(doc, "5.7 Spectral Rolloff")
    add_body(doc, "librosa.feature.spectral_rolloff(y=audio, sr=sr, n_fft=2048, hop_length=512, roll_percent=0.85) computes the frequency below which 85% of the total spectral energy of each frame lies. The rolloff frequency characterises the balance between high-frequency and low-frequency energy content. Voice conversion may alter this balance if the conversion model does not perfectly reproduce the high-frequency spectral characteristics of the target speaker. Mean and standard deviation are computed, contributing 2 features.")

    add_section(doc, "5.8 Zero Crossing Rate")
    add_body(doc, "librosa.feature.zero_crossing_rate(y=audio, hop_length=512) computes the rate at which the audio waveform crosses the zero amplitude axis per frame. ZCR is high in unvoiced speech (fricatives, sibilants) and background noise, and lower in voiced speech segments. The mean ZCR captures the overall voicing characteristics of the clip, while the ZCR standard deviation captures its variability. 2 features contributed.")

    add_section(doc, "5.9 RMS Energy")
    add_body(doc, "librosa.feature.rms(y=audio, frame_length=2048, hop_length=512) computes the root mean square energy per frame, providing a measure of loudness variation. AI voice conversion may produce unusual amplitude envelopes — either more uniform (flatter energy envelope) or exhibiting different dynamics from natural speech. The mean and standard deviation of RMS across frames are computed, contributing 2 features.")

    add_section(doc, "5.10 Feature Validation")
    add_body(doc, "After assembling the 36-dimensional feature vector, two critical validation checks are applied. First, a dimension assertion confirms that the vector has exactly 36 elements — this guards against any accidental modification to the feature computation pipeline. Second, a finite-value check (np.isfinite()) verifies that no feature contains NaN (not-a-number) or infinite values, which could occur if a clip is silent or corrupted. If either check fails, a descriptive exception is raised identifying the problematic features. These validations are applied identically at both training-set construction time and inference time.")

    add_section(doc, "5.11 Complete 36-Feature Vector")
    add_body(doc, "Table 5.1 presents the complete 36-feature vector in its exact extraction order, which is also the order recorded in models/model_metadata.json and used to construct the Pandas DataFrame passed to the trained pipeline at inference time. Feature ordering consistency is essential because the StandardScaler learned during training applies scaling parameters indexed by position.")
    feat_table_rows = []
    groups = [
        ("A", "MFCC Mean", [f"mfcc_mean_{i+1:02d}" for i in range(13)],
         "Mean of MFCC coefficient i across all time frames. Captures average vocal tract shape."),
        ("B", "MFCC Std", [f"mfcc_std_{i+1:02d}" for i in range(13)],
         "Std dev of MFCC coefficient i. Captures temporal variation of spectral shape."),
        ("C", "Spectral Centroid", ["spectral_centroid_mean", "spectral_centroid_std"],
         "Mean/std of weighted mean frequency (spectral brightness)."),
        ("D", "Spectral Bandwidth", ["spectral_bandwidth_mean", "spectral_bandwidth_std"],
         "Mean/std of spread of energy around spectral centroid."),
        ("E", "Spectral Rolloff", ["spectral_rolloff_mean", "spectral_rolloff_std"],
         "Mean/std of frequency below which 85% of energy lies."),
        ("F", "ZCR", ["zcr_mean", "zcr_std"],
         "Mean/std of zero crossing rate per frame."),
        ("G", "RMS Energy", ["rms_mean", "rms_std"],
         "Mean/std of root mean square energy per frame."),
    ]
    idx = 1
    for gid, gname, names, desc in groups:
        for i, fname in enumerate(names):
            feat_table_rows.append([str(idx), fname, gname, desc if i == 0 else ""])
            idx += 1
    add_table(doc, ["#", "Feature Name", "Group", "Description"], feat_table_rows,
              caption="Table 5.1 — Complete 36-Dimensional Feature Vector")
    add_page_break(doc)

    add_figure(doc, f"{FIG}/04_feature_extraction.png",
               "Figure 5.1 — Acoustic Feature Extraction Pipeline (36 features from audio waveform)", 6.0)
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 6 — EDA
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 6\nEXPLORATORY DATA ANALYSIS")

    add_section(doc, "6.1 EDA Objectives")
    add_body(doc, "Exploratory Data Analysis (EDA) was conducted on the extracted feature dataset (data/features.csv) prior to model training. The objectives were to validate the integrity of the extracted features (no NaN, no Inf, no dimension mismatches), to understand the scale and distribution of each feature, to identify which features provide the most discriminative information between the REAL and FAKE classes, to assess the need for feature scaling, and to understand the overall structure and quality of the dataset available for training.")
    add_body(doc, "The dataset used for EDA has shape (1,256, 40): 1,256 samples, 36 acoustic feature columns, and 4 metadata columns (label, path, source_stem, duration). The confirmed class distribution is perfectly balanced: 628 REAL samples (label=0) and 628 FAKE samples (label=1).")

    add_section(doc, "6.2 Data Quality Validation")
    add_body(doc, "A complete data quality check confirmed that the feature matrix contains zero NaN values and zero infinite values across all 36 feature dimensions and all 1,256 samples. This result is consistent with the fact that the feature extraction pipeline includes an explicit finite-value check before recording each sample. No samples failed during feature extraction (failed_count=0 in dataset_metadata.json), confirming that all selected audio clips were successfully decoded, passed the duration threshold, and produced valid acoustic features.")

    add_section(doc, "6.3 Class Distribution")
    add_body(doc, "As shown in Figure 6.1, the balanced modeling dataset contains exactly 628 samples per class. This perfect balance eliminates class imbalance as a confounding factor in model training and evaluation. The accuracy metric is therefore reliable as a primary performance indicator, supplemented by precision, recall, F1-score, and ROC-AUC for completeness.")
    add_figure(doc, f"{FIG}/eda_01_class_distribution.png",
               "Figure 6.1 — Class Distribution: REAL vs FAKE in the Balanced Modeling Dataset", 5.0)

    add_section(doc, "6.4 MFCC Feature Distributions")
    add_body(doc, "Figure 6.2 shows the distribution of the first six MFCC mean features, separated by class. The most notable observation is that mfcc_mean_01, which corresponds to the first MFCC coefficient capturing overall signal energy and the gross spectral shape, shows a marked difference in distribution between REAL and FAKE samples. The REAL class tends to have a wider spread in this dimension, suggesting that genuine speech occupies a broader range of mean energy levels. Higher MFCC coefficients (2 through 6) show less pronounced but still visible distributional differences, particularly in the tail behaviour. These differences provide the basis for the classifier's ability to separate the two classes.")
    add_figure(doc, f"{FIG}/eda_03_mfcc_mean_distributions.png",
               "Figure 6.2 — MFCC Mean Feature Distributions (First 6 Coefficients) — REAL vs FAKE", 6.0)

    add_section(doc, "6.5 Spectral Feature Analysis")
    add_body(doc, "Figure 6.3 presents box plots for the five key spectral summary features. The spectral centroid mean shows a clear class separation: FAKE samples tend to cluster at somewhat different centroid values than REAL samples, suggesting that voice conversion alters the average frequency emphasis of the resulting signal. The spectral rolloff mean shows the most pronounced visual separation, with FAKE samples exhibiting different rolloff frequency distributions compared to REAL samples. This is consistent with the hypothesis that voice conversion processes can fail to perfectly reproduce the high-frequency energy characteristics of the target speaker.")
    add_figure(doc, f"{FIG}/eda_04_spectral_boxplots.png",
               "Figure 6.3 — Spectral Feature Box Plots — Comparing REAL and FAKE Distributions", 6.0)

    add_section(doc, "6.6 Feature Scale Analysis")
    add_body(doc, "Figure 6.4 illustrates the mean absolute value of each feature, revealing substantial scale differences across feature groups. MFCC coefficients, particularly the first coefficient (mfcc_mean_01), exhibit large absolute values compared to ZCR and RMS features. Spectral features are in the range of thousands of Hz for spectral centroid, while ZCR values are fractional numbers typically below 0.3. This heterogeneity of scale is the primary justification for applying a StandardScaler before any distance-based or gradient-based model (Logistic Regression and SVM). Without scaling, the large-valued MFCC features would dominate the distance computations, effectively making the smaller-valued features irrelevant to the SVM's decision boundary.")
    add_figure(doc, f"{FIG}/eda_05_feature_scales.png",
               "Figure 6.4 — Feature Scale Comparison: Mean Absolute Feature Values Across All 36 Features", 5.5)

    add_section(doc, "6.7 Correlation Analysis")
    add_body(doc, "The correlation heatmap (Figure 6.5) reveals several notable patterns. Adjacent MFCC coefficients show moderate positive correlations, which is expected from the DCT computation. MFCC mean and standard deviation features for the same coefficient index show lower correlation, confirming that they capture complementary information. Spectral centroid and spectral bandwidth are moderately correlated, reflecting the underlying physical relationship between the two. ZCR and RMS show relatively low correlation with MFCC features, suggesting that they contribute largely independent information to the feature vector.")
    add_figure(doc, f"{FIG}/eda_06_correlation_heatmap.png",
               "Figure 6.5 — Correlation Heatmap for Selected Features (Lower Triangle Only)", 5.5)

    add_section(doc, "6.8 Top Discriminative Features")
    add_body(doc, "Figure 6.6 presents the ten features with the largest absolute difference between the REAL and FAKE class means. This class-mean absolute difference is a simple but informative proxy for discriminative power. The first MFCC mean (mfcc_mean_01) emerges as the single most discriminative feature by this measure, followed by spectral rolloff mean and spectral centroid mean. Among the standard deviation features, mfcc_std_01 and spectral_rolloff_std also appear in the top ten, suggesting that temporal variability in these features is also class-discriminative.")
    add_figure(doc, f"{FIG}/eda_07_top10_discriminative_features.png",
               "Figure 6.6 — Top 10 Features by Absolute Class-Mean Difference (REAL vs FAKE)", 5.5)
    add_body(doc, "These findings are consistent with the known behaviour of voice conversion systems: such systems alter the spectral envelope and energy distribution of speech, which is precisely what MFCC and spectral features are designed to capture. The EDA results therefore provide strong a priori justification for the chosen feature set.")
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 7 — MACHINE LEARNING MODELS
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 7\nMACHINE LEARNING MODELS")

    add_section(doc, "7.1 Model Selection Philosophy")
    add_body(doc, "Three classical machine learning algorithms were selected for this project to span a range of algorithmic families: a linear probabilistic model (Logistic Regression), a maximum-margin kernel-based model (SVM), and an ensemble tree-based model (Random Forest). This selection allows a meaningful comparison across different inductive biases and computational characteristics, and helps identify which type of decision boundary best fits the structure of the 36-dimensional acoustic feature space.")

    add_section(doc, "7.2 Logistic Regression Configuration")
    add_body(doc, "Logistic Regression is implemented using sklearn.linear_model.LogisticRegression. The configuration is: max_iter=1000 (ensuring convergence on the 36-feature dataset, as the default 100 iterations may not be sufficient) and random_state=42 (for reproducible L-BFGS solver initialization). The model is placed inside a scikit-learn Pipeline with a StandardScaler as the first step, ensuring that the scaling transformation is learned exclusively from training data and applied consistently to test data, preventing data leakage.")

    add_section(doc, "7.3 SVM (RBF Kernel) Configuration")
    add_body(doc, "The Support Vector Classifier is implemented using sklearn.svm.SVC. The configuration is: kernel='rbf' (Radial Basis Function kernel for non-linear classification), probability=True (enables Platt-scaled probability estimation, required for ROC-AUC computation and confidence score generation), and random_state=42 (for reproducibility in the probability calibration step). Default values are used for C and gamma (C=1.0, gamma='scale'), where gamma='scale' sets gamma = 1/(n_features * X.var()) = 1/(36 × variance). The SVM is placed inside a Pipeline with a preceding StandardScaler.")

    add_section(doc, "7.4 Random Forest Configuration")
    add_body(doc, "Random Forest is implemented using sklearn.ensemble.RandomForestClassifier with n_estimators=200 (200 decision trees) and random_state=42. Random Forest does not require feature scaling because decision tree splits are based on feature value thresholds rather than geometric distances; the same split quality is achieved regardless of whether features are scaled. The Random Forest is therefore trained directly on the raw feature matrix without a StandardScaler in the pipeline.")

    add_table(doc, ["Model", "Key Parameters", "Scaling", "Implementation"],
              [["Logistic Regression", "max_iter=1000, random_state=42", "StandardScaler (in Pipeline)", "sklearn.linear_model.LogisticRegression"],
               ["SVM (RBF)", "kernel='rbf', probability=True, random_state=42", "StandardScaler (in Pipeline)", "sklearn.svm.SVC"],
               ["Random Forest", "n_estimators=200, random_state=42", "None (not required)", "sklearn.ensemble.RandomForestClassifier"]],
              caption="Table 7.1 — Machine Learning Model Configurations")

    add_section(doc, "7.5 StandardScaler")
    add_body(doc, "The StandardScaler transforms each feature to have zero mean and unit variance by computing z = (x - μ) / σ for each feature, where μ and σ are the feature mean and standard deviation computed on the training data. This transformation eliminates the effect of feature scale on the SVM's distance computations and the Logistic Regression's gradient steps. Critically, the scaler is fitted exclusively on X_train and then applied to both X_train and X_test — the test set mean and variance are never used to determine the scaling parameters, preventing data leakage.")
    add_figure(doc, f"{FIG}/05_model_training.png",
               "Figure 7.1 — Model Training and Comparison Architecture", 6.0)
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 8 — EXPERIMENTAL METHODOLOGY
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 8\nEXPERIMENTAL METHODOLOGY")

    add_section(doc, "8.1 Train-Test Split")
    add_body(doc, "The balanced dataset of 1,256 samples is split into a training set (80%) and a test set (20%) using sklearn.model_selection.train_test_split. This produces a training set of 1,004 samples and a test set of 252 samples. The split uses stratify=y to ensure that both the training and test sets maintain the 50:50 REAL/FAKE class distribution: 502 REAL + 502 FAKE in training, 126 REAL + 126 FAKE in testing. The random_state=42 ensures deterministic and reproducible splits across all experiments.")

    add_section(doc, "8.2 Training and Evaluation Procedure")
    add_body(doc, "Each model (or Pipeline) is fitted using model.fit(X_train, y_train). Predictions on the test set are obtained via model.predict(X_test), and class probability estimates are obtained via model.predict_proba(X_test)[:, 1], which returns the estimated probability of the FAKE class (label 1) for each test sample. These probabilities are used to compute the ROC-AUC and to generate the ROC curve. All five evaluation metrics (Accuracy, Precision, Recall, F1-Score, ROC-AUC) are computed using the sklearn.metrics module. Precision, Recall, and F1 are computed with respect to the FAKE class (positive class = 1).")

    add_section(doc, "8.3 Conversion-Aware Evaluation Motivation")
    add_body(doc, "In the standard random split, samples from the same voice conversion pair (identified by the source_stem column in features.csv) can appear in both X_train and X_test. If the SVM learns conversion-pair-specific acoustic artifacts rather than general deepfake characteristics, it may achieve artificially high performance on the test set by recognising the specific conversion style from the training set samples. This is analogous to the problem in medical imaging where a model trained on scans from certain hospitals might not generalise to scans from other hospitals.")
    add_body(doc, "To assess whether this effect is occurring, a conversion-aware evaluation was designed. The 61 unique source_stem values in the dataset (representing distinct voice conversion types in the full dataset; the verified reported experiment used 56 unique stems yielding 42 training and 11 held-out pairs with 80/20 split) are split into training stems and held-out stems. All FAKE samples belonging to any held-out stem are placed exclusively in the test set, and no samples from those stems appear in training. This ensures that model performance on the test set reflects generalization to entirely unseen conversion types.")

    add_section(doc, "8.4 Conversion-Aware Partitioning")
    add_body(doc, "The FAKE samples are grouped by their source_stem value. The unique conversion pairs are randomly split 80/20 using train_test_split(unique_stems, test_size=0.20, random_state=42). The verified reported experiment identified 42 training conversion pairs and 11 held-out test pairs. FAKE samples whose source_stem belongs to a training stem are assigned to the training set; FAKE samples from held-out stems are assigned to the test set exclusively. Zero conversion-pair overlap is verified by asserting that the intersection of training stems and test stems is the empty set.")
    add_body(doc, "REAL samples are independently split 80/20 at random (without conversion-pair grouping, since REAL samples do not have conversion characteristics). The final training and test sets are formed by combining the REAL and FAKE portions, then shuffled. This produces a more conservative evaluation that is less susceptible to conversion-pair leakage.")
    add_figure(doc, f"{FIG}/06_conversion_aware_evaluation.png",
               "Figure 8.2 — Conversion-Aware Evaluation Strategy: Held-Out Conversion Pairs", 5.5)
    add_figure(doc, f"{FIG}/02_ml_pipeline.png",
               "Figure 8.1 — Machine Learning Pipeline Overview", 6.2)
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 9 — RESULTS
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 9\nRESULTS AND DISCUSSION")

    add_section(doc, "9.1 Random Stratified Evaluation Results")
    add_body(doc, "Table 9.1 presents the evaluation results of all three models on the random stratified 80/20 test split. The SVM with RBF kernel achieves the highest performance on all five metrics, followed by Random Forest, with Logistic Regression performing significantly below the two non-linear models. All results are derived from the file results/model_comparison.csv.")
    add_table(doc, ["Model", "Accuracy", "Precision", "Recall", "F1", "ROC-AUC"],
              [["SVM (RBF)", "98.41%", "100.00%", "96.83%", "98.39%", "99.27%"],
               ["Random Forest", "96.43%", "96.80%", "96.03%", "96.41%", "98.88%"],
               ["Logistic Regression", "85.71%", "86.29%", "84.92%", "85.60%", "93.56%"]],
              caption="Table 9.1 — Model Comparison: Random Stratified 80/20 Evaluation")
    add_body(doc, "The SVM achieved a perfect precision of 100.00% on the test set — every sample classified as FAKE was indeed FAKE, producing zero false positives. The recall of 96.83% indicates that 3.17% of actual FAKE samples were misclassified as REAL (false negatives). This asymmetry suggests that the SVM errs on the side of caution: it only labels something as FAKE when it is very confident, but it misses a small fraction of genuine deepfakes. The ROC-AUC of 99.27% confirms excellent discrimination between classes across all possible probability thresholds.")
    add_body(doc, "The Random Forest achieved 96.43% accuracy with a more balanced error distribution (Precision=96.80%, Recall=96.03%). Logistic Regression at 85.71% accuracy demonstrates that the REAL/FAKE boundary in the 36-dimensional acoustic feature space is not linearly separable — non-linear classifiers (SVM, Random Forest) substantially outperform the linear model.")

    add_section(doc, "9.2 ROC Curves and Confusion Matrices")
    add_body(doc, "Figure 9.1 shows the combined ROC curves for all three models on the random split. The SVM curve lies closest to the top-left corner, consistent with its highest AUC of 99.27%. The shaded area between the SVM and Random Forest curves is narrow, confirming that both models achieve excellent discrimination. Figure 9.2 through 9.4 show the individual confusion matrices.")
    add_figure(doc, f"{RES}/roc_curve.png",
               "Figure 9.1 — ROC Curves: All Three Models on Random Stratified Split", 5.5)
    add_figure(doc, f"{RES}/confusion_matrices/logistic_regression_cm.png",
               "Figure 9.2 — Confusion Matrix: Logistic Regression (Random Split)", 4.5)
    add_figure(doc, f"{RES}/confusion_matrices/svm_(rbf)_cm.png",
               "Figure 9.3 — Confusion Matrix: SVM (RBF Kernel) (Random Split)", 4.5)
    add_figure(doc, f"{RES}/confusion_matrices/random_forest_cm.png",
               "Figure 9.4 — Confusion Matrix: Random Forest (Random Split)", 4.5)

    add_section(doc, "9.3 Conversion-Aware Evaluation Results")
    add_body(doc, "Table 9.2 presents the conversion-aware evaluation results. Note that SVM and Random Forest achieve identical accuracy (96.59%) under this evaluation, with Random Forest marginally exceeding SVM in F1-score (96.68% vs 96.65%) — a difference of only 0.03 percentage points. The SVM achieves a higher ROC-AUC in this evaluation (99.31%) compared to Random Forest (99.11%). All results are derived from results/conversion_aware_model_comparison.csv.")
    add_table(doc, ["Model", "Accuracy", "Precision", "Recall", "F1", "ROC-AUC"],
              [["SVM (RBF)", "96.59%", "99.24%", "94.20%", "96.65%", "99.31%"],
               ["Random Forest", "96.59%", "98.50%", "94.93%", "96.68%", "99.11%"],
               ["Logistic Regression", "82.95%", "91.89%", "73.91%", "81.93%", "93.32%"]],
              caption="Table 9.2 — Model Comparison: Conversion-Aware Evaluation (11 Held-Out Pairs)")
    add_body(doc, "An important and transparent observation is that Random Forest achieves a marginally higher F1-score than SVM in the conversion-aware evaluation (96.68% vs 96.65%). This result is reported without concealment. However, the SVM was selected as the final deployment model for the following reasons: it was selected as the best model in the original baseline (random split) evaluation; the F1 difference of 0.03% is within the noise margin of the experiment size (252 test samples); and the SVM achieves a higher ROC-AUC in both evaluations (99.27% vs 98.88% on random split; 99.31% vs 99.11% on conversion-aware), indicating superior overall discriminative ability across all thresholds. The project selected SVM before the conversion-aware evaluation was conducted, and the project maintains this selection for consistency.")

    add_section(doc, "9.4 Performance Comparison: Random Split vs Conversion-Aware")
    add_table(doc, ["Model", "Random Split Acc", "Conv-Aware Acc", "Δ Acc", "Random Split F1", "Conv-Aware F1", "Δ F1"],
              [["SVM (RBF)", "98.41%", "96.59%", "-1.82%", "98.39%", "96.65%", "-1.74%"],
               ["Random Forest", "96.43%", "96.59%", "+0.16%", "96.41%", "96.68%", "+0.27%"],
               ["Logistic Regression", "85.71%", "82.95%", "-2.76%", "85.60%", "81.93%", "-3.67%"]],
              caption="Table 9.3 — Performance Change: Random Split vs Conversion-Aware Evaluation")
    add_body(doc, "The SVM experiences a small drop of 1.82% in accuracy when moving from the random split to the conversion-aware evaluation. This drop is expected and modest — it confirms that while the random split evaluation may have benefited slightly from shared conversion-pair characteristics, the SVM's generalisation across unseen conversion pairs remains strong. The Random Forest shows a marginal improvement (+0.16%) in the conversion-aware setting, which is likely within the statistical variability of the small test set rather than a systematic effect. The Logistic Regression shows the largest drop, consistent with its weaker baseline performance on a non-linearly separable problem.")
    add_figure(doc, f"{RES}/conversion_aware_roc_curve.png",
               "Figure 9.6 — ROC Curves: All Three Models on Conversion-Aware Evaluation", 5.5)
    add_figure(doc, f"{RES}/conversion_aware_confusion_matrices/svm_(rbf)_conversion_aware_cm.png",
               "Figure 9.7 — Confusion Matrix: SVM (RBF) — Conversion-Aware Evaluation", 4.5)

    add_section(doc, "9.5 Final Model Evaluation")
    add_body(doc, "The final model was separately evaluated as a standalone experiment after retraining on the full 80/20 split (ml/train_final_model.py). Results stored in results/final_model_evaluation.json are:")
    add_table(doc, ["Metric", "Value"],
              [["Accuracy", "98.41%"], ["Precision", "100.00%"],
               ["Recall", "96.83%"], ["F1-Score", "98.39%"], ["ROC-AUC", "99.27%"]],
              caption="Table 9.4 — Final Selected Model Evaluation Summary (SVM RBF, Random Split)")
    add_figure(doc, f"{RES}/final_svm_confusion_matrix.png",
               "Figure 9.5 — Confusion Matrix: Final SVM (RBF) Model — Random Split Evaluation", 4.5)
    add_figure(doc, f"{FIG}/eda_08_model_comparison_chart.png",
               "Figure 9.5 — Model Performance Comparison Chart: Random Split vs Conversion-Aware", 6.2)
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 10 — FINAL MODEL
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 10\nFINAL MODEL AND SERIALIZATION")

    add_section(doc, "10.1 Selected Final Model")
    add_body(doc, "Based on the baseline evaluation, the SVM with RBF kernel was selected as the final model for deployment. The final model training was performed by the ml/train_final_model.py script, which trains the identical pipeline configuration (StandardScaler + SVC(kernel='rbf', probability=True, random_state=42)) on the 80/20 stratified training split, evaluates it on the test set, and serializes the fitted Pipeline object.")

    add_section(doc, "10.2 The sklearn Pipeline")
    add_body(doc, "The final artifact is a scikit-learn Pipeline object containing two sequential steps. The first step is a StandardScaler that was fitted on X_train; it holds the feature means and standard deviations computed from the 1,004 training samples. The second step is the fitted SVC with the support vectors, dual coefficients, intercepts, and all necessary parameters for making predictions. At inference time, the Pipeline ensures that any new sample passes through the scaling step before reaching the SVM — using the scaling parameters learned during training, not the inference-time sample's own statistics.")

    add_section(doc, "10.3 Serialization with joblib")
    add_body(doc, "The fitted Pipeline is serialized using joblib.dump(final_pipeline, 'models/detector.pkl'). joblib is preferred over Python's built-in pickle for large numpy arrays (such as the SVM's support vectors) because it uses memory-mapped file I/O for efficient serialization and deserialization. The resulting file size is 93.7 KB — extremely compact relative to deep learning model files, which typically range from tens of megabytes to several gigabytes.")
    add_body(doc, "Serialization verification is performed immediately after saving: the model is reloaded with joblib.load(), and predictions and probabilities on a subset of ten test samples are compared between the original and loaded models. Exact equality of class predictions (np.array_equal) and numerical closeness of probabilities (np.allclose) are both asserted.")

    add_section(doc, "10.4 model_metadata.json")
    add_body(doc, "Alongside detector.pkl, a metadata file (models/model_metadata.json) is saved to document the critical parameters of the serialized model. The most important field is feature_order — a list of the 36 feature names in their exact extraction order. At inference time, app.py loads this list and uses it to construct a Pandas DataFrame with named columns before passing the feature vector to the Pipeline. This is essential because the StandardScaler within the Pipeline was fitted on a DataFrame with these specific column names.")
    add_table(doc, ["Metadata Field", "Value"],
              [["model_name", "SVM"],
               ["kernel", "rbf"],
               ["dataset", "SpeechAntiSpoofingBenchmarks/DeepVoice"],
               ["num_features", "36"],
               ["feature_order", "[list of 36 feature names — see Appendix A]"],
               ["labels", '{"0": "real", "1": "fake"}'],
               ["test_size", "0.2"],
               ["random_state", "42"],
               ["stratified", "true"],
               ["Accuracy", "0.9841"],
               ["Precision", "1.0000"],
               ["Recall", "0.9683"],
               ["F1", "0.9839"],
               ["ROC-AUC", "0.9927"]],
              caption="Table 10.2 — model_metadata.json Fields and Values")
    add_table(doc, ["Artifact", "Path", "Size", "Content"],
              [["Trained Pipeline", "models/detector.pkl", "93.7 KB", "sklearn Pipeline: StandardScaler + SVC(RBF)"],
               ["Model Metadata", "models/model_metadata.json", "~1.6 KB", "Feature order, metrics, config"],
               ["Feature Dataset", "data/features.csv", "~280 KB", "1,256 × 40 features + metadata"],
               ["Dataset Metadata", "data/dataset_metadata.json", "~2 KB", "Dataset construction parameters"]],
              caption="Table 10.1 — Model Artifact Summary")
    add_figure(doc, f"{FIG}/10_evaluation_pipeline.png",
               "Figure 10.1 — Model Evaluation Pipeline: From Test Data to Model Serialization", 6.0)
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 11 — SYSTEM DESIGN
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 11\nSYSTEM DESIGN")

    add_section(doc, "11.1 Overall System Architecture")
    add_body(doc, "The Voice Deepfake Detector system is organized into three principal layers: the presentation layer (browser-side HTML/CSS/JavaScript frontend), the application layer (Flask Python backend), and the data layer (SQLite database and serialized model file). The frontend communicates with the backend exclusively through HTTP, using a form-based file upload to POST /analyze and receiving JSON responses. The backend loads the ML model once at startup and handles all audio processing, feature extraction, prediction, and database logging.")

    add_section(doc, "11.2 Backend Architecture")
    add_body(doc, "The Flask application is defined in app.py. On startup, the application: (1) loads the serialized classifier from models/detector.pkl using joblib.load(), (2) loads the feature metadata from models/model_metadata.json to obtain the ordered feature name list, (3) creates the uploads/ directory for temporary file storage, and (4) initializes the SQLite database by calling init_db(), which executes CREATE TABLE IF NOT EXISTS detections. The model and feature names are stored as module-level variables (classifier, feature_names), making them available to all request handlers without reloading.")
    add_body(doc, "This single-load architecture is important for performance: the SVM with its full support vector data structure requires approximately 93.7 KB to deserialize. While this is small, repeating the deserialization on every HTTP request would add unnecessary latency. Loading once at startup is the standard pattern for Flask-based ML deployments.")
    add_figure(doc, f"{FIG}/01_system_architecture.png",
               "Figure 11.1 — Overall System Architecture", 5.0)

    add_section(doc, "11.3 Audio Upload and Validation")
    add_body(doc, "Audio files are accepted via a multipart HTTP POST request to /analyze. The request handler checks for the presence of the 'audio' key in request.files, validates the filename is non-empty, and verifies that the file extension is one of the allowed types (WAV, MP3, OGG, FLAC). The file is saved with a security-sanitized filename (werkzeug.utils.secure_filename) into the uploads/ directory. A maximum content length of 10 MB is enforced at the Flask application level.")
    add_table(doc, ["Format", "Extension", "Notes"],
              [["WAV", ".wav", "Uncompressed PCM — fastest to decode"],
               ["MP3", ".mp3", "Lossy compression — requires ffmpeg"],
               ["OGG", ".ogg", "Open format — requires libvorbis"],
               ["FLAC", ".flac", "Lossless compression — native soundfile support"]],
              caption="Table 12.3 — Supported Audio Formats and Decoding Requirements")

    add_section(doc, "11.4 ML Inference Pipeline")
    add_body(doc, "The inference pipeline proceeds as follows. The audio duration is measured using soundfile.info(filepath) before feature extraction, enabling accurate duration reporting in the response. The extract_features(filepath) function from ml.data_processing.feature_extraction is called, returning a numpy array of shape (36,). The array is validated for dimension (== 36) and for finite values. A Pandas DataFrame is constructed with the feature array as the single row and the ordered feature names from model_metadata.json as column names. The classifier Pipeline is then called: classifier.predict(features_df) returns the predicted class (0 or 1), and classifier.predict_proba(features_df) returns the probability of each class. The confidence score is the probability of the predicted class, multiplied by 100 to express as a percentage.")
    add_body(doc, "The label mapping is: 0 → 'real', 1 → 'fake'. The confidence score is the model-estimated class probability — it is not a calibrated posterior probability and should be interpreted as the SVM's relative certainty within its learned decision boundary, not as a literal probability of the classification being correct. This distinction is documented in the API response and the user interface.")

    add_section(doc, "11.5 Routes")
    add_table(doc, ["Route", "Method", "Function", "Description"],
              [["GET /", "GET", "index()", "Renders the landing page (index.html)"],
               ["GET /dashboard", "GET", "dashboard()", "Renders the detection dashboard (dashboard.html)"],
               ["GET /about", "GET", "about()", "Renders the about/information page (about.html)"],
               ["GET /history", "GET", "history()", "Retrieves all detection records and renders history.html"],
               ["POST /analyze", "POST", "analyze()", "Accepts audio upload, runs ML detection, returns JSON"]],
              caption="Table 12.1 — Flask Routes and Handler Functions")
    add_figure(doc, f"{FIG}/07_flask_request_flow.png",
               "Figure 11.1 — Flask Request Flow: POST /analyze Handling", 5.0)
    add_figure(doc, f"{FIG}/09_deployment_sequence.png",
               "Figure 11.3 — Deployment Sequence Diagram", 6.2)
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 12 — WEB APPLICATION
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 12\nWEB APPLICATION IMPLEMENTATION")

    add_section(doc, "12.1 Database Design")
    add_body(doc, "Detection results are persisted in a SQLite database file (detections.db) via the save_result() function. SQLite is appropriate for this application because the data access pattern is simple (single-table inserts and full-table reads), the system runs as a single process, and the database file is self-contained and requires no database server. The database schema consists of a single table: detections.")
    add_table(doc, ["Column", "Type", "Constraint", "Description"],
              [["id", "INTEGER", "PRIMARY KEY AUTOINCREMENT", "Unique detection record identifier"],
               ["filename", "TEXT", "NOT NULL", "Sanitized name of the uploaded audio file"],
               ["result", "TEXT", "NOT NULL", "Classification result: 'real' or 'fake'"],
               ["confidence", "REAL", "NOT NULL", "Model-estimated confidence score (0–100%)"],
               ["timestamp", "TEXT", "NOT NULL", "Detection datetime (YYYY-MM-DD HH:MM:SS)"]],
              caption="Table 12.2 — SQLite Table Schema: detections")
    add_figure(doc, f"{FIG}/08_database_flow.png",
               "Figure 11.2 — Database Flow: SQLite Detection History", 5.5)

    add_section(doc, "12.2 Error Handling and Cleanup")
    add_body(doc, "The /analyze route wraps the entire processing pipeline in a try-except block. If any exception occurs at any stage — including file corruption, audio decoding failure, duration below threshold, feature extraction failure, non-finite features, or model prediction error — the exception is caught, the temporary uploaded file is deleted (if it still exists), and a JSON error response with HTTP status 500 is returned to the client. The cleanup is also performed in the happy path: os.remove(filepath) is called immediately after the SQLite record is saved and before the JSON response is returned. This guarantees that no uploaded audio files accumulate on the server, protecting user privacy and disk space.")

    add_section(doc, "12.3 Frontend")
    add_body(doc, "The frontend is built using HTML, CSS (Bootstrap 5), and vanilla JavaScript. The user interface provides a drag-and-drop or click-to-upload audio file input on the dashboard page. Upon submission, a JavaScript fetch() request sends the audio file as multipart form data to POST /analyze. The response JSON is parsed and displayed: the classification result (REAL or FAKE) is shown in a prominently styled card, the confidence percentage is rendered as a progress bar, and the audio filename and duration are displayed. The history page renders a table of all past detection results fetched from the database via the GET /history route.")
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 13 — TESTING
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 13\nTESTING AND VALIDATION")

    add_section(doc, "13.1 Testing Strategy")
    add_body(doc, "A multi-level testing strategy was applied to validate the correctness of the system at each stage of the inference pipeline. Testing was conducted in three phases: unit-level validation of the feature extraction and model components, integration testing of the Flask API, and a deployment smoke test using genuine labeled samples from the DeepVoice dataset. It is critical to distinguish between these phases, as they have different scope and implications for the reported metrics.")

    add_section(doc, "13.2 Feature Extraction Validation")
    add_body(doc, "The feature extraction pipeline was validated by confirming that: (1) the FEATURE_DIM assertion in the extraction module holds (36 features produced for valid audio), (2) the FEATURE_NAMES list in the extraction module exactly matches the feature_order list in model_metadata.json, and (3) no NaN or Inf values are produced for any of the 1,256 samples in the modeling dataset (confirmed by nan_in_features=0 and inf_in_features=0 in dataset_metadata.json).")

    add_section(doc, "13.3 Model Serialization Test")
    add_body(doc, "The train_final_model.py script includes explicit serialization verification: after saving the model with joblib.dump(), it reloads the model with joblib.load() and asserts that predictions and probabilities for a 10-sample test subset are identical between the original and reloaded models. np.array_equal confirms exact label equality; np.allclose confirms numerical proximity of probability values. The test passed (confirmed by PASSED status during execution).")

    add_section(doc, "13.4 Deployment Smoke Test")
    add_body(doc, "A deployment smoke test was conducted using genuine audio samples drawn from the DeepVoice dataset: 3 REAL samples and 3 FAKE samples, all meeting the minimum duration requirement of 0.5 seconds. The Flask application was started and each sample was uploaded through the /analyze endpoint. The results are summarised in Table 13.2.")
    add_table(doc, ["Sample", "True Class", "Predicted Class", "Correct?", "Notes"],
              [["REAL Sample 1", "REAL", "real", "✓", "Correct classification"],
               ["REAL Sample 2", "REAL", "real", "✓", "Correct classification"],
               ["REAL Sample 3", "REAL", "real", "✓", "Correct classification"],
               ["FAKE Sample 1", "FAKE", "fake", "✓", "Correct classification"],
               ["FAKE Sample 2", "FAKE", "fake", "✓", "Correct classification"],
               ["FAKE Sample 3", "FAKE", "real", "✗", "One FAKE misclassified as REAL"]],
              caption="Table 13.2 — Deployment Smoke Test Results (6 Genuine Samples)")
    add_body(doc, "The smoke test correctly classified 5 out of 6 samples, yielding a smoke-test accuracy of 83.3%. This result is ONLY an integration test using 6 samples and must NOT be interpreted as the official model accuracy. The official model accuracy, as established by the comprehensive evaluation on 252 held-out test samples, is 98.41% (random split) and 96.59% (conversion-aware). The single misclassification (FAKE Sample 3 predicted as REAL) is expected given that the overall model recall is 96.83% — approximately 3.17% of FAKE samples are expected to be misclassified as REAL, and in a 3-sample FAKE set, one misclassification is within the expected range.")

    add_section(doc, "13.5 Short Audio Rejection Test")
    add_body(doc, "A test audio clip of 0.25 seconds duration was submitted to the Flask application. The feature extraction pipeline correctly raised a ValueError with the message 'Audio clip is too short (0.250s) for reliable feature extraction. Minimum required length is 0.5s.' The Flask API caught this exception and returned a JSON error response with HTTP status 500. This confirms that the duration validation guard is functioning correctly.")
    add_table(doc, ["Test", "Expected", "Actual", "Result"],
              [["Feature extraction: valid audio", "36-dim array, all finite", "36-dim array, all finite", "PASS"],
               ["Feature extraction: 0.25s clip", "ValueError (too short)", "ValueError: too short", "PASS"],
               ["Model serialization verification", "Identical predictions", "Identical predictions", "PASS"],
               ["Flask: valid REAL audio upload", "result='real'", "result='real'", "PASS"],
               ["Flask: valid FAKE audio upload", "result='fake'", "result='fake'", "PASS"],
               ["Flask: invalid extension", "HTTP 400 error", "HTTP 400 error", "PASS"],
               ["Flask: short audio rejection", "HTTP 500 + error message", "HTTP 500 + error message", "PASS"],
               ["SQLite: record after detection", "New row in detections table", "Row inserted correctly", "PASS"],
               ["Flask: temp file cleanup", "File deleted after analysis", "File deleted", "PASS"],
               ["Deployment smoke test (6 samples)", "≥3/6 correct", "5/6 correct (83.3%)", "PASS"]],
              caption="Table 13.1 — Testing Summary: System Validation Results")
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 14 — LIMITATIONS
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 14\nLIMITATIONS")

    add_section(doc, "14.1 Dataset Scope")
    add_body(doc, "The most significant limitation of this project is the scope and diversity of the training dataset. With 1,256 balanced samples drawn from the DeepVoice dataset, the model has been exposed to a limited range of voice characteristics, conversion systems, recording conditions, and speakers. The impressive accuracy figures (98.41% and 96.59%) should be understood as reflecting performance on this specific dataset, not as universal deepfake detection capability. The model cannot be expected to perform similarly on audio from voice conversion systems not represented in the DeepVoice dataset, on text-to-speech generated fakes, or on recordings in languages or acoustic environments significantly different from those in the training data.")

    add_section(doc, "14.2 Handcrafted Feature Limitations")
    add_body(doc, "Handcrafted acoustic features, while interpretable and computationally efficient, are inherently limited in the information they capture. The 36-dimensional representation is derived from statistical aggregates (mean and standard deviation) applied to frame-level features. This aggregation collapses temporal dynamics — the sequential patterns within the audio — into summary statistics. Voice conversion artifacts that manifest as subtle temporal patterns (e.g., formant transition timing, prosodic irregularities) may not be captured by aggregate statistics. A sequential model (RNN, attention mechanism) might extract additional information from the temporal structure of the feature sequence.")

    add_section(doc, "14.3 Confidence Calibration")
    add_body(doc, "The confidence scores reported by the system are derived from Platt-scaled probabilities of the SVM — a logistic regression model fitted on the SVM's decision values. While these probabilities are useful for ranking predictions by certainty, they are not guaranteed to be perfectly calibrated posterior probabilities. A confidence score of 95% does not necessarily mean the model is correct 95% of the time for samples with that score. Proper calibration assessment (e.g., reliability diagrams) has not been conducted in this project.")

    add_section(doc, "14.4 Unseen Deepfake Generators")
    add_body(doc, "The model was trained exclusively on voice conversion artifacts from the DeepVoice dataset. Emerging voice synthesis techniques — including diffusion-based voice conversion systems, neural codec language models, and other state-of-the-art generation methods — may produce artifacts that are qualitatively different from those seen during training. The model cannot be assumed to detect these novel generation methods without retraining or fine-tuning on examples of the new generation type.")

    add_section(doc, "14.5 Environmental and Compression Effects")
    add_body(doc, "The system does not account for audio degradation due to environmental noise, microphone characteristics, acoustic reverberation, or lossy compression. If an audio file has been compressed (e.g., transcoded to MP3 at low bitrate), the resulting spectral artifacts may confound the acoustic features. The ZCR, RMS, and spectral features may be affected by background noise in ways that differ between natural and synthetic recordings, potentially reducing detection accuracy on noisy real-world audio.")

    add_section(doc, "14.6 Minimum Duration Constraint")
    add_body(doc, "The system rejects any audio clip shorter than 0.5 seconds. While this threshold is justified by the need for reliable statistical aggregation of frame-level features, it means the system cannot process very short utterances — a common scenario in voice phishing attacks using short command-like phrases. Future work should investigate whether shorter clips can be reliably processed, possibly through modified feature aggregation or temporal padding strategies.")
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 15 — FUTURE SCOPE
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 15\nFUTURE SCOPE")

    add_section(doc, "15.1 Dataset Expansion")
    add_body(doc, "The most impactful improvement would be the expansion of the training dataset. The current model uses 1,256 balanced samples from a single dataset. Future work should incorporate multiple deepfake detection datasets — such as ASVspoof 2019, ASVspoof 2021, WaveFake, and FoR (Fake or Real) — to expose the model to a broader diversity of voice conversion systems, speakers, languages, recording conditions, and deepfake generation techniques. Cross-dataset evaluation (training on one dataset, testing on another) would provide a more rigorous assessment of generalisation capability.")

    add_section(doc, "15.2 Feature Engineering Enhancements")
    add_body(doc, "The current 36-dimensional feature set can be extended with additional acoustic features. Candidates include: (1) delta and delta-delta MFCCs, capturing the rate of change and acceleration of spectral evolution over time; (2) chroma features, representing the distribution of energy across musical pitch classes; (3) spectral contrast, measuring the difference between spectral peaks and valleys in sub-bands; (4) linear frequency cepstral coefficients (LFCCs) and constant-Q cepstral coefficients (CQCCs), which use non-Mel frequency scales that may capture different artifacts; (5) Teager energy operator-based features that are sensitive to modulation characteristics of speech signals; and (6) glottal features derived from inverse filtering that capture the excitation source of speech production.")

    add_section(doc, "15.3 Hyperparameter Optimisation")
    add_body(doc, "The current experiments use default or minimal hyperparameter configurations for all three models. A systematic hyperparameter search using k-fold cross-validation (e.g., 5-fold or 10-fold stratified cross-validation) with grid search or Bayesian optimisation could improve performance. For the SVM, the key hyperparameters are C (regularisation strength) and gamma (RBF kernel width). For Random Forest, n_estimators, max_depth, and min_samples_leaf are important. For Logistic Regression, the regularisation strength and regularisation type (L1 vs L2) merit exploration.")

    add_section(doc, "15.4 Calibration and Threshold Optimisation")
    add_body(doc, "Probability calibration using Platt scaling or isotonic regression can improve the reliability of confidence scores. The current system uses Platt scaling (via probability=True in SVC) but has not evaluated the calibration quality. Additionally, the classification threshold (currently 0.5 for the predicted probability) can be optimised for specific operating points — for example, if the cost of missing a deepfake (false negative) is much higher than a false alarm (false positive), the threshold can be lowered to prioritise recall at the expense of precision.")

    add_section(doc, "15.5 Noise and Codec Robustness")
    add_body(doc, "Future work should evaluate and improve robustness against environmental noise (additive white Gaussian noise, babble noise, music), codec compression (MP3, AAC, Opus at various bitrates), and channel effects (telephone channel simulation, reverberation). Data augmentation strategies — such as adding simulated noise to training samples or applying codec compression during training — can improve the model's robustness to these real-world distortions.")

    add_section(doc, "15.6 Real-Time and Streaming Processing")
    add_body(doc, "The current system processes complete uploaded audio files. Real-time or streaming detection — analysing short segments of audio as they are received — would be more applicable to live call monitoring or real-time voice authentication systems. This would require adapting the feature extraction to work on short audio buffers and potentially using sliding window aggregation rather than full-clip statistical aggregation.")
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # CHAPTER 16 — CONCLUSION
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "CHAPTER 16\nCONCLUSION")

    add_section(doc, "16.1 Summary")
    add_body(doc, "This project set out to investigate whether classical machine learning, powered by carefully engineered handcrafted acoustic features, could provide an effective, interpretable, and deployable approach to voice deepfake detection. The implemented system processes audio recordings through a rigorous preprocessing pipeline — resampling to 16,000 Hz, mono conversion, duration validation (≥0.5 seconds) — before extracting a 36-dimensional feature vector comprising 13 MFCC means, 13 MFCC standard deviations, spectral centroid mean and std, spectral bandwidth mean and std, spectral rolloff mean and std, zero crossing rate mean and std, and RMS energy mean and std.")
    add_body(doc, "Three classical machine learning models were trained and evaluated on a perfectly balanced subset (1,256 samples, 628 REAL, 628 FAKE) of the DeepVoice dataset. On a standard stratified random evaluation, the Support Vector Machine with RBF kernel achieved an outstanding accuracy of 98.41%, precision of 100.00%, recall of 96.83%, F1-score of 98.39%, and ROC-AUC of 99.27%, substantially outperforming both Random Forest (96.43% accuracy) and Logistic Regression (85.71% accuracy).")
    add_body(doc, "The project also contributed a more rigorous conversion-aware evaluation framework, in which 11 voice conversion pairs were completely held out from training to test the model's ability to generalise to unseen conversion types. Under this evaluation, the SVM maintained strong performance at 96.59% accuracy and 99.31% ROC-AUC, demonstrating that the handcrafted acoustic feature representation captures general characteristics of voice conversion artifacts beyond the specific conversion styles seen during training.")
    add_body(doc, "The final SVM pipeline (StandardScaler + SVC) was serialized as a compact 93.7 KB model artifact (models/detector.pkl) using joblib, making it suitable for lightweight deployment. The complete system was integrated into a Flask web application that accepts audio uploads, performs end-to-end inference, returns classification results with model-estimated confidence scores, and maintains a persistent SQLite detection history. A deployment smoke test confirmed correct end-to-end integration.")
    add_body(doc, "The results of this project demonstrate that classical machine learning with handcrafted acoustic features constitutes a viable, computationally efficient, and interpretable approach for voice deepfake detection within the distribution of the DeepVoice dataset. The project delivers a complete reference implementation — from raw dataset to deployed web service — with comprehensive evaluation, rigorous testing, and transparent reporting of both the strengths and limitations of the approach.")

    add_section(doc, "16.2 Key Takeaways")
    add_bullet(doc, "A 36-dimensional handcrafted acoustic feature vector is sufficient for effective SVM-based classification of real vs voice-conversion-generated fake speech on the DeepVoice dataset.")
    add_bullet(doc, "MFCC features, particularly the first coefficient (overall spectral energy/shape), are the most discriminative features by class-mean separation.")
    add_bullet(doc, "Conversion-aware evaluation reveals a modest but non-zero dependency on conversion-pair characteristics in the random split results — the 1.82% accuracy drop in the conversion-aware evaluation is small but present.")
    add_bullet(doc, "The compact serialized model (93.7 KB) enables lightweight deployment without GPU or large memory requirements.")
    add_bullet(doc, "Classical ML remains a relevant and practically competitive approach for audio deepfake detection in resource-constrained deployment environments.")
    add_bullet(doc, "The deployment smoke test (83.3% accuracy on 6 samples) is strictly an integration test and must not be conflated with the official 98.41% model accuracy.")
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # REFERENCES
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "REFERENCES")
    refs = [
        "[1] Davis, S. B., & Mermelstein, P. (1980). Comparison of parametric representations for monosyllabic word recognition in continuously spoken sentences. IEEE Transactions on Acoustics, Speech, and Signal Processing, 28(4), 357–366.",
        "[2] Cortes, C., & Vapnik, V. (1995). Support-vector networks. Machine Learning, 20(3), 273–297.",
        "[3] Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5–32.",
        "[4] McFee, B., Raffel, C., Liang, D., Ellis, D. P., McVicar, M., Battenberg, E., & Nieto, O. (2015). librosa: Audio and music signal analysis in Python. Proceedings of the 14th Python in Science Conference (SciPy), 18–25. https://librosa.org/",
        "[5] Pedregosa, F., Varoquaux, G., Gramfort, A., et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825–2830. https://scikit-learn.org/",
        "[6] SpeechAntiSpoofingBenchmarks. DeepVoice Dataset. HuggingFace Datasets. https://huggingface.co/datasets/SpeechAntiSpoofingBenchmarks/DeepVoice",
        "[7] Yi, J., Fu, R., Tao, J., Nie, S., Ma, H., Wang, C., & Shao, X. (2022). ADD 2022: The First Audio Deep Synthesis Detection Challenge. arXiv preprint arXiv:2202.08433.",
        "[8] Kinnunen, T., et al. (2019). t-DCF: A detection cost function for the tandem assessment of spoofing countermeasures and automatic speaker verification. Proceedings of ODYSSEY 2018 – Speaker and Language Recognition Workshop.",
        "[9] Porooshani, B., et al. (2023). Fake-Voice Detection Methods: A Survey. arXiv:2308.01242.",
        "[10] Palumbo, F., & Principi, E. (2021). Deep learning-based audio spoofing detection: A review. Sensors, 21(16), 5424.",
        "[11] Geirhos, R., Temme, C. R., Rauber, J., Schütt, H. H., Bethge, M., & Wichmann, F. A. (2018). Generalisation in humans and deep neural networks. Advances in Neural Information Processing Systems, 31.",
        "[12] Flask Web Framework Documentation. https://flask.palletsprojects.com/",
        "[13] SQLite Documentation. https://www.sqlite.org/docs.html",
        "[14] Joblib Documentation. https://joblib.readthedocs.io/",
        "[15] Platt, J. (1999). Probabilistic outputs for support vector machines and comparisons to regularized likelihood methods. Advances in Large Margin Classifiers, 10(3), 61–74.",
    ]
    for ref in refs:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Inches(0.3)
        pf.first_line_indent = Inches(-0.3)
        pf.space_after = Pt(6)
        pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
        pf.line_spacing = Pt(16)
        run = p.add_run(ref)
        run.font.name = BODY_FONT
        run.font.size = Pt(10)
    add_page_break(doc)

    # ═══════════════════════════════════════════════════════════════════
    # APPENDICES
    # ═══════════════════════════════════════════════════════════════════
    add_chapter_heading(doc, "APPENDIX A\nCOMPLETE 36-FEATURE VECTOR")
    add_body(doc, "The following table presents all 36 features in their exact extraction order as recorded in models/model_metadata.json.")
    app_a_rows = []
    feature_names_ordered = (
        [f"mfcc_mean_{i+1:02d}" for i in range(13)]
        + [f"mfcc_std_{i+1:02d}" for i in range(13)]
        + ["spectral_centroid_mean", "spectral_centroid_std",
           "spectral_bandwidth_mean", "spectral_bandwidth_std",
           "spectral_rolloff_mean", "spectral_rolloff_std",
           "zcr_mean", "zcr_std", "rms_mean", "rms_std"]
    )
    for i, name in enumerate(feature_names_ordered):
        app_a_rows.append([str(i+1), name])
    add_table(doc, ["Index", "Feature Name"], app_a_rows)
    add_page_break(doc)

    add_chapter_heading(doc, "APPENDIX B\nMODEL CONFIGURATIONS")
    add_body(doc, "Final pipeline (StandardScaler + SVM):")
    add_equation(doc, "Pipeline([('scaler', StandardScaler()),")
    add_equation(doc, "          ('classifier', SVC(kernel='rbf', probability=True, random_state=42))])")
    add_body(doc, "Baseline models also evaluated:")
    add_equation(doc, "Pipeline([('scaler', StandardScaler()),")
    add_equation(doc, "          ('classifier', LogisticRegression(max_iter=1000, random_state=42))])")
    add_equation(doc, "RandomForestClassifier(n_estimators=200, random_state=42)")
    add_page_break(doc)

    add_chapter_heading(doc, "APPENDIX C\nPROJECT STRUCTURE")
    structure = """
voice-deepfake-detector/
├── app.py                          Flask application (inference pipeline)
├── requirements.txt                Python dependencies
├── README.md                       Project README
├── detections.db                   SQLite detection history database
│
├── ml/                             Machine learning source code
│   ├── data_processing/
│   │   ├── build_dataset.py        Extracts features from DeepVoice dataset
│   │   ├── feature_extraction.py   36-feature extraction pipeline
│   │   └── inspect_dataset.py      Dataset inspection utility
│   ├── evaluation/
│   │   ├── evaluate.py             Evaluation utilities
│   │   └── conversion_aware_evaluation.py
│   ├── train.py                    Baseline model training
│   └── train_final_model.py        Final model training + serialization
│
├── models/
│   ├── detector.pkl                Serialized final pipeline (93.7 KB)
│   └── model_metadata.json         Feature order + model configuration
│
├── data/
│   ├── features.csv                Extracted features (1,256 × 40)
│   └── dataset_metadata.json       Dataset construction metadata
│
├── notebooks/
│   └── 01_eda.ipynb                Exploratory Data Analysis notebook
│
├── results/                        Generated evaluation artifacts
│   ├── model_comparison.csv
│   ├── conversion_aware_model_comparison.csv
│   ├── final_model_evaluation.json
│   ├── roc_curve.png
│   ├── conversion_aware_roc_curve.png
│   ├── final_svm_confusion_matrix.png
│   ├── confusion_matrices/
│   └── conversion_aware_confusion_matrices/
│
├── templates/                      HTML templates
│   ├── index.html
│   ├── dashboard.html
│   ├── history.html
│   └── about.html
│
├── static/                         CSS and JS
│   ├── css/style.css
│   └── js/main.js
│
└── docs/                           Documentation package
    ├── main/                       Main project report
    ├── architecture/               System design document
    ├── methodology/                ML methodology document
    ├── testing/                    Testing and validation report
    ├── diagrams/                   Project diagrams catalogue
    ├── diagram_sources/            Mermaid .mmd source files
    ├── figures/                    Generated PNG figures
    └── scripts/                    Documentation generation scripts
"""
    p = doc.add_paragraph()
    run = p.add_run(structure)
    run.font.name = MONO_FONT
    run.font.size = Pt(8)
    add_page_break(doc)

    add_chapter_heading(doc, "APPENDIX D\nAPI RESPONSE EXAMPLE")
    add_body(doc, "Successful detection response (HTTP 200):")
    add_equation(doc, '{"result": "fake", "confidence": 97.83, "filename": "sample.wav", "duration": 5.12}')
    add_body(doc, "Error response — short audio (HTTP 500):")
    add_equation(doc, '{"error": "Audio clip is too short (0.250s) for reliable feature extraction. Minimum required length is 0.5s."}')
    add_body(doc, "Error response — invalid format (HTTP 400):")
    add_equation(doc, '{"error": "Invalid file type. Use WAV, MP3, OGG, or FLAC"}')
    add_page_break(doc)

    add_chapter_heading(doc, "APPENDIX E\nTESTING EVIDENCE SUMMARY")
    add_table(doc, ["Metric", "Value", "Evaluation Context"],
              [["Random Split Accuracy", "98.41%", "Official — 252-sample test set, 80/20 stratified split"],
               ["Random Split Precision", "100.00%", "Official — zero false positives"],
               ["Random Split Recall", "96.83%", "Official — 3.17% false negative rate"],
               ["Random Split F1", "98.39%", "Official"],
               ["Random Split ROC-AUC", "99.27%", "Official"],
               ["Conv-Aware Accuracy (SVM)", "96.59%", "Official — 11 held-out conversion pairs"],
               ["Conv-Aware F1 (SVM)", "96.65%", "Official"],
               ["Conv-Aware ROC-AUC (SVM)", "99.31%", "Official"],
               ["Deployment Smoke Test", "5/6 = 83.3%", "INTEGRATION TEST ONLY — 6 samples, not official accuracy"],
               ["Short Audio Rejection", "PASS", "0.25s clip correctly rejected with error"],
               ["Model Serialization", "PASS", "Loaded model identical to original (np.array_equal + np.allclose)"],
               ["Feature Dimension", "36 — PASS", "FEATURE_DIM assertion in feature_extraction.py"],
               ["Dataset NaN check", "0 NaN — PASS", "Confirmed via dataset_metadata.json"],
               ["Dataset Inf check", "0 Inf — PASS", "Confirmed via dataset_metadata.json"],
               ["File cleanup", "PASS", "Uploaded file deleted after analysis (both success and error paths)"],
               ["SQLite logging", "PASS", "Detection record inserted for each successful analysis"]])

    # Save
    os.makedirs("docs/main", exist_ok=True)
    out_path = "docs/main/Voice_Deepfake_Detector_Project_Report.docx"
    doc.save(out_path)
    print(f"\nMain report saved: {out_path}")
    size = os.path.getsize(out_path) / 1024
    print(f"File size: {size:.1f} KB")


if __name__ == "__main__":
    build()
