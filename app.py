
from flask import Flask, request, render_template, jsonify, redirect, url_for
from transformers import pipeline
from werkzeug.utils import secure_filename
import sqlite3
import os
import time
from datetime import datetime

# ── App Configuration
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024  # 10MB max file size

ALLOWED_EXTENSIONS = {'wav', 'mp3', 'ogg', 'flac'}

# ── Load AI Model (runs once when app starts)
print("Loading AI model... please wait...")
classifier = pipeline(
    "audio-classification",
    model="mo-thecreator/deepfake-audio-detection"
)
print("✅ Model loaded successfully!")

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
        start_time = time.time()
        result = classifier(filepath)
        end_time = time.time()

        label      = result[0]['label']       # 'fake' or 'real'
        confidence = round(result[0]['score'] * 100, 2)
        duration   = round(end_time - start_time, 2)

        # ── Save to Database 
        save_result(filename, label, confidence)

        # ── Delete the uploaded file after analysis 
        os.remove(filepath)

        return jsonify({
            'result':     label,
            'confidence': confidence,
            'filename':   filename,
            'duration':   duration
        })

    except Exception as e:
        # If something goes wrong, clean up and return error
        if os.path.exists(filepath):
            os.remove(filepath)
        return jsonify({'error': str(e)}), 500


# ── Start the App 
if __name__ == '__main__':
    os.makedirs('uploads', exist_ok=True)
    init_db()
    app.run(debug=True)