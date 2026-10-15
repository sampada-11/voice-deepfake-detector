
from flask import Flask, request, render_template, jsonify, redirect, url_for
from werkzeug.utils import secure_filename
import sqlite3
import os
import time
from datetime import datetime
import joblib
import numpy as np
import pandas as pd
import pathlib
import json
import soundfile as sf

from ml.data_processing.feature_extraction import extract_features

# ── App Configuration
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10MB max file size

ALLOWED_EXTENSIONS = {'wav', 'mp3', 'ogg', 'flac'}

# ── Load Classical ML Model (runs once when app starts)
print("Loading Classical ML model... please wait...")
models_dir = pathlib.Path(__file__).resolve().parent / "models"
model_path = models_dir / "detector.pkl"
metadata_path = models_dir / "model_metadata.json"

if not model_path.exists():
    raise FileNotFoundError(f"Final model not found at {model_path}. Train the model first.")

if not metadata_path.exists():
    raise FileNotFoundError(f"Metadata not found at {metadata_path}. Needed for feature names.")

classifier = joblib.load(model_path)

with open(metadata_path, 'r') as f:
    metadata = json.load(f)
feature_names = metadata['feature_order']

print("Classical ML detector loaded successfully!")

# ── Database Setup 
def init_db():
    """Creates the database and table if they don't exist"""
    conn = sqlite3.connect('detections.db')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS detections (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            filename  TEXT    NOT NULL,
            result    TEXT    NOT NULL,
            confidence REAL   NOT NULL,
            timestamp TEXT    NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def save_result(filename, result, confidence):
    """Saves a detection result to the database"""
    conn = sqlite3.connect('detections.db')
    conn.execute(
        "INSERT INTO detections (filename, result, confidence, timestamp) VALUES (?, ?, ?, ?)",
        (filename, result, confidence, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    )
    conn.commit()
    conn.close()

def get_all_results():
    """Fetches all past detection results"""
    conn = sqlite3.connect('detections.db')
    rows = conn.execute(
        "SELECT * FROM detections ORDER BY timestamp DESC"
    ).fetchall()
    conn.close()
    return rows

# ── Helper Functions 
def allowed_file(filename):
    """Checks if uploaded file has an allowed extension"""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ── Routes (Pages) 

@app.route('/')
def index():
    """Landing page"""
    return render_template('index.html')


@app.route('/dashboard')
def dashboard():
    """Main detection page"""
    return render_template('dashboard.html')


@app.route('/about')
def about():
    """About and use cases page"""
    return render_template('about.html')


@app.route('/history')
def history():
    """Detection history log page"""
    logs = get_all_results()
    return render_template('history.html', logs=logs)


@app.route('/analyze', methods=['POST'])
def analyze():
    """Receives audio file, runs AI detection, returns result"""
    
    # Check if file was actually sent
    if 'audio' not in request.files:
        return jsonify({'error': 'No file uploaded'}), 400

    file = request.files['audio']

    # Check if a file was selected
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400

    # Check file extension
    if not allowed_file(file.filename):
        return jsonify({'error': 'Invalid file type. Use WAV, MP3, OGG, or FLAC'}), 400

    # Save file safely
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    try:
        # ── Run AI Detection 
        
        # Calculate actual audio duration instead of inference time
        audio_info = sf.info(filepath)
        duration = round(audio_info.duration, 2)
        
        # 1. Extract 36 acoustic features
        features = extract_features(filepath)
        
        # 2. Validation
        if features.shape[0] != 36:
            raise ValueError(f"Expected exactly 36 features, got {features.shape[0]}.")
            
        if np.isnan(features).any() or np.isinf(features).any():
            raise ValueError("Extracted features contain NaN or infinite values.")
        
        # 3. Prediction
        # Convert to DataFrame with exact feature names to satisfy sklearn
        features_df = pd.DataFrame([features], columns=feature_names)
        
        prediction = classifier.predict(features_df)[0]
        probabilities = classifier.predict_proba(features_df)[0]
        
        # Map prediction back to 'real' or 'fake'
        # Training used 0 for REAL and 1 for FAKE
        classes = classifier.classes_
        pred_idx = list(classes).index(prediction)
        prob = probabilities[pred_idx]
        
        label = "fake" if prediction == 1 else "real"
        confidence = round(prob * 100, 2)

        # ── NLP Semantic Analysis 
        from ml.nlp_analysis import transcribe_and_analyze
        nlp_result = transcribe_and_analyze(filepath)
        
        # ── Fusion Rule (Pillar A) 
        if label == "fake":
            verdict = "Red"
            reason = nlp_result["reason"] if nlp_result["reason"] else "This voice sounds computer-made. Call your family."
        elif nlp_result["semantic_risk"] == "high":
            verdict = "Red"
            reason = nlp_result["reason"]
        elif nlp_result["semantic_risk"] == "medium":
            verdict = "Amber"
            reason = nlp_result["reason"]
        else:
            verdict = "Green"
            reason = "Safe"

        # ── Save to Database 
        save_result(filename, label, confidence)

        # ── Delete the uploaded file after analysis 
        os.remove(filepath)

        return jsonify({
            'result':     label,
            'confidence': confidence,
            'filename':   filename,
            'duration':   duration,
            'verdict':    verdict,
            'reason':     reason,
            'transcript': nlp_result['transcript'],
            'tactics':    nlp_result['tactics']
        })

    except Exception as e:
        # If something goes wrong, clean up and return error
        if os.path.exists(filepath):
            try:
                os.remove(filepath)
            except:
                pass
        return jsonify({'error': str(e)}), 500

@app.route('/analyze_text', methods=['POST'])
def analyze_text():
    """Receives text (SMS/WhatsApp) and returns smishing classification result"""
    data = request.get_json()
    if not data or 'text' not in data:
        return jsonify({'error': 'No text provided'}), 400
        
    text_content = data['text']
    
    from ml.text_analysis import analyze_text_message
    result = analyze_text_message(text_content)
    
    return jsonify(result)

@app.route('/analyze_link', methods=['POST'])
def analyze_link_route():
    """Receives a URL and returns link classification result"""
    data = request.get_json()
    if not data or 'url' not in data:
        return jsonify({'error': 'No URL provided'}), 400
        
    url_content = data['url']
    
    from ml.link_analysis import analyze_link
    result = analyze_link(url_content)
    
    return jsonify(result)

# ── Start the App 
if __name__ == '__main__':
    os.makedirs('uploads', exist_ok=True)
    init_db()
    app.run(debug=False, host='127.0.0.1', port=5000)