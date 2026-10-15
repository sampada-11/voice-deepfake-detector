import speech_recognition as sr
import soundfile as sf
import librosa
import os

KEYWORDS_SCAM = {
    "authority": ["police", "cbi", "trai", "rbi", "customs", "officer", "inspector", "court"],
    "threat": ["arrest", "disconnection", "cut off", "jail", "warrant", "frozen", "suspend", "penalty"],
    "secrecy": ["do not tell", "secret", "don't tell anyone", "alone", "keep this confidential", "hide"],
    "action": ["otp", "install", "download", "anydesk", "quicksupport", "pay", "transfer", "bank details", "pin"]
}

def transcribe_and_analyze(filepath):
    """
    Transcribes audio to text and analyzes for scam keywords.
    Returns a dict with transcript, intent flags, and semantic risk level.
    """
    # 1. Convert to temporary WAV for SpeechRecognition
    temp_wav = filepath + "_temp.wav"
    transcript = ""
    try:
        y, sr_rate = librosa.load(filepath, sr=16000)
        sf.write(temp_wav, y, sr_rate)
        
        # 2. Transcribe
        recognizer = sr.Recognizer()
        with sr.AudioFile(temp_wav) as source:
            audio_data = recognizer.record(source)
        
        try:
            transcript = recognizer.recognize_google(audio_data, language="en-IN") # Using Indian English
        except sr.UnknownValueError:
            transcript = ""
        except sr.RequestError as e:
            print(f"ASR Request Error: {e}")
            transcript = "" 
    except Exception as e:
        print(f"Error during transcription: {e}")
        transcript = ""
    finally:
        if os.path.exists(temp_wav):
            try:
                os.remove(temp_wav)
            except:
                pass

    # 3. Analyze Transcript
    text_lower = transcript.lower()
    detected_tactics = []
    
    if not text_lower:
        return {
            "transcript": "",
            "tactics": [],
            "semantic_risk": "low",
            "reason": ""
        }
        
    for category, words in KEYWORDS_SCAM.items():
        if any(word in text_lower for word in words):
            detected_tactics.append(category)
            
    semantic_risk = "low"
    reason = ""
    
    # Simple rule logic for Hackathon MVP
    if "authority" in detected_tactics and "threat" in detected_tactics:
        semantic_risk = "high"
        reason = "Police never arrest or threaten over a phone call. Hang up."
    elif "action" in detected_tactics and "authority" in detected_tactics:
        semantic_risk = "high"
        reason = "Officials never ask for OTPs or app installs. This is fake."
    elif "secrecy" in detected_tactics:
        semantic_risk = "high"
        reason = "Honest people never say do not tell your family. Hang up."
    elif "action" in detected_tactics:
        semantic_risk = "medium"
        reason = "Careful: caller wants you to take urgent action or share OTP."
    elif len(detected_tactics) > 0:
        semantic_risk = "medium"
        reason = "Suspicious words detected. Be careful."
        
    return {
        "transcript": transcript,
        "tactics": detected_tactics,
        "semantic_risk": semantic_risk,
        "reason": reason
    }
