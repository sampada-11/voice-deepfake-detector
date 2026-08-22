"""
feature_extraction.py
=====================
Project : Detection of AI-Generated Voice Using Acoustic Features
          and Classical Machine Learning

Responsibility
--------------
Provide two public functions:

    extract_features(filepath)              -> np.ndarray, shape (36,)
    extract_features_from_bytes(raw_bytes)  -> np.ndarray, shape (36,)

The first is used by app.py at inference time (takes a file path).
The second is used by build_dataset.py during offline training-set
construction (takes raw FLAC/WAV bytes from the HuggingFace dataset so
we never have to write audio to disk).

Both call the same internal routine _extract_from_array() so the feature
definition is IDENTICAL at training time and inference time.

Feature set (36 features total)
--------------------------------
Group                  | Coefficients | Stat  | Features
-----------------------|--------------|-------|--------
A. MFCC                | 13           | mean  | 13
                       | 13           | std   | 13
B. Spectral Centroid   |  1           | mean  |  1
                       |  1           | std   |  1
C. Spectral Bandwidth  |  1           | mean  |  1
                       |  1           | std   |  1
D. Spectral Rolloff    |  1           | mean  |  1
                       |  1           | std   |  1
E. Zero Crossing Rate  |  1           | mean  |  1
                       |  1           | std   |  1
F. RMS Energy          |  1           | mean  |  1
                       |  1           | std   |  1
                                        TOTAL  36

Dependencies
------------
    librosa  >= 1.0
    soundfile >= 0.12
    numpy    >= 1.24

Do NOT add extra features (chroma, delta-MFCCs, etc.) without explicitly
updating FEATURE_NAMES and the FEATURE_DIM assertion.
"""

import io
import os

import librosa
import numpy as np
import soundfile as sf

# ---------------------------------------------------------------------------
# Audio loading constants
# ---------------------------------------------------------------------------

TARGET_SR    = 16_000   # All audio is resampled/verified at this rate (Hz)
MIN_DURATION = 0.5      # Clips shorter than this (seconds) are rejected

# ---------------------------------------------------------------------------
# STFT / feature-extraction constants
# KEEP THESE FIXED — training and inference must use the same values
# ---------------------------------------------------------------------------

N_FFT      = 2048   # FFT window size in samples (~128 ms at 16 kHz)
HOP_LENGTH = 512    # Hop between frames in samples (~32 ms at 16 kHz)
N_MFCC     = 13     # Number of MFCC coefficients

# ---------------------------------------------------------------------------
# Feature names — one entry per output dimension, in extraction order
# ---------------------------------------------------------------------------

FEATURE_NAMES: list[str] = (
    # A. MFCCs (13 mean + 13 std = 26)
    [f"mfcc_mean_{i+1:02d}" for i in range(N_MFCC)]
    + [f"mfcc_std_{i+1:02d}"  for i in range(N_MFCC)]
    # B. Spectral Centroid (2)
    + ["spectral_centroid_mean", "spectral_centroid_std"]
    # C. Spectral Bandwidth (2)
    + ["spectral_bandwidth_mean", "spectral_bandwidth_std"]
    # D. Spectral Rolloff (2)
    + ["spectral_rolloff_mean", "spectral_rolloff_std"]
    # E. Zero Crossing Rate (2)
    + ["zcr_mean", "zcr_std"]
    # F. RMS Energy (2)
    + ["rms_mean", "rms_std"]
)

FEATURE_DIM: int = len(FEATURE_NAMES)
assert FEATURE_DIM == 36, f"Expected 36 features, got {FEATURE_DIM}"


# ---------------------------------------------------------------------------
# Internal core routine
# ---------------------------------------------------------------------------

def _extract_from_array(audio: np.ndarray, sr: int) -> np.ndarray:
    """Compute the 36-feature vector from a mono float audio array.

    Parameters
    ----------
    audio : np.ndarray, shape (n_samples,)
        Mono floating-point audio signal.
    sr : int
        Sample rate of the audio signal (Hz).

    Returns
    -------
    np.ndarray, shape (36,), dtype float64
        Feature vector in FEATURE_NAMES order.

    Raises
    ------
    ValueError
        If the clip is shorter than MIN_DURATION, or if any computed
        feature is non-finite (NaN / Inf).
    """
    # ── Resample to TARGET_SR if necessary ───────────────────────────────────
    if sr != TARGET_SR:
        audio = librosa.resample(audio, orig_sr=sr, target_sr=TARGET_SR)
        sr = TARGET_SR

    # ── Duration guard ────────────────────────────────────────────────────────
    duration = len(audio) / sr
    if duration < MIN_DURATION:
        raise ValueError(
            f"Audio clip is too short ({duration:.3f}s) for reliable feature "
            f"extraction. Minimum required length is {MIN_DURATION}s. "
            "Check whether the clip is silent or truncated."
        )

    # ── A. MFCCs ──────────────────────────────────────────────────────────────
    # Mel-Frequency Cepstral Coefficients capture the spectral envelope of
    # the vocal tract shape.  13 coefficients are a standard choice for
    # speech analysis.  Mean and std across time frames collapse variable-
    # length clips to a fixed-size representation.
    mfccs      = librosa.feature.mfcc(
        y=audio, sr=sr,
        n_mfcc=N_MFCC,
        n_fft=N_FFT,
        hop_length=HOP_LENGTH
    )                                       # shape: (N_MFCC, T)
    mfcc_means = np.mean(mfccs, axis=1)    # shape: (N_MFCC,)
    mfcc_stds  = np.std( mfccs, axis=1)    # shape: (N_MFCC,)

    # ── B. Spectral Centroid ──────────────────────────────────────────────────
    # Weighted mean frequency — indicates "brightness" of the sound.
    # AI voice conversion may shift the spectral centre of mass.
    centroid      = librosa.feature.spectral_centroid(
        y=audio, sr=sr, n_fft=N_FFT, hop_length=HOP_LENGTH
    )                                               # shape: (1, T)
    centroid_mean = float(np.mean(centroid))
    centroid_std  = float(np.std( centroid))

    # ── C. Spectral Bandwidth ─────────────────────────────────────────────────
    # Spread of frequencies around the centroid; measures tonal vs noisy.
    bandwidth      = librosa.feature.spectral_bandwidth(
        y=audio, sr=sr, n_fft=N_FFT, hop_length=HOP_LENGTH
    )
    bandwidth_mean = float(np.mean(bandwidth))
    bandwidth_std  = float(np.std( bandwidth))

    # ── D. Spectral Rolloff ───────────────────────────────────────────────────
    # Frequency below which 85 % of the total spectral energy lies.
    # Differentiates speech clarity and high-frequency artefacts.
    rolloff      = librosa.feature.spectral_rolloff(
        y=audio, sr=sr, n_fft=N_FFT, hop_length=HOP_LENGTH, roll_percent=0.85
    )
    rolloff_mean = float(np.mean(rolloff))
    rolloff_std  = float(np.std( rolloff))

    # ── E. Zero Crossing Rate ─────────────────────────────────────────────────
    # Rate at which the signal changes sign per frame.  High in unvoiced /
    # noisy speech; may differ between natural and synthetic voice.
    zcr      = librosa.feature.zero_crossing_rate(
        y=audio, hop_length=HOP_LENGTH
    )
    zcr_mean = float(np.mean(zcr))
    zcr_std  = float(np.std( zcr))

    # ── F. RMS Energy ─────────────────────────────────────────────────────────
    # Root-mean-square energy per frame; measures loudness variation.
    # AI voice conversion may produce unusual energy envelopes.
    rms      = librosa.feature.rms(
        y=audio, frame_length=N_FFT, hop_length=HOP_LENGTH
    )
    rms_mean = float(np.mean(rms))
    rms_std  = float(np.std( rms))

    # ── Assemble vector in declared FEATURE_NAMES order ───────────────────────
    feature_vector = np.concatenate([
        mfcc_means,                             # 13
        mfcc_stds,                              # 13
        [centroid_mean,  centroid_std],         #  2
        [bandwidth_mean, bandwidth_std],        #  2
        [rolloff_mean,   rolloff_std],          #  2
        [zcr_mean,       zcr_std],              #  2
        [rms_mean,       rms_std],              #  2
    ]).astype(np.float64)                       # total: 36

    # ── Dimension assertion ───────────────────────────────────────────────────
    if len(feature_vector) != FEATURE_DIM:
        raise RuntimeError(
            f"Feature vector dimension mismatch: got {len(feature_vector)}, "
            f"expected {FEATURE_DIM}."
        )

    # ── Finite-value check ────────────────────────────────────────────────────
    bad_mask = ~np.isfinite(feature_vector)
    if bad_mask.any():
        bad_names = [FEATURE_NAMES[i] for i in np.where(bad_mask)[0]]
        raise ValueError(
            f"Non-finite values detected in features {bad_names}. "
            "The audio clip may be silent, corrupted, or too short."
        )

    return feature_vector


# ---------------------------------------------------------------------------
# Public API — file-path interface (used by app.py at inference time)
# ---------------------------------------------------------------------------

def extract_features(filepath: str) -> np.ndarray:
    """Load an audio file from disk and return a 36-dim acoustic feature vector.

    This is the primary public function.  It is called by app.py at
    inference time after the user uploads an audio file.

    Parameters
    ----------
    filepath : str
        Absolute or relative path to a WAV, MP3, OGG, or FLAC file.

    Returns
    -------
    np.ndarray, shape (36,), dtype float64
        Feature vector ordered according to FEATURE_NAMES.

    Raises
    ------
    FileNotFoundError  if the file does not exist.
    RuntimeError       if the file cannot be decoded.
    ValueError         if the clip is too short or has non-finite features.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Audio file not found: '{filepath}'")

    try:
        # mono=True ensures mono conversion; sr=None preserves native rate
        audio, sr = librosa.load(filepath, sr=None, mono=True)
    except Exception as exc:
        raise RuntimeError(
            f"Could not read audio file '{filepath}': {exc}"
        ) from exc

    return _extract_from_array(audio, sr)


# ---------------------------------------------------------------------------
# Public API — raw-bytes interface (used by build_dataset.py)
# ---------------------------------------------------------------------------

def extract_features_from_bytes(
    audio_bytes: bytes,
    source_label: str = "unknown"
) -> np.ndarray:
    """Decode raw audio bytes and return a 36-dim acoustic feature vector.

    Used by build_dataset.py so we never write audio files to disk during
    offline training-set construction.  The bytes come from the HuggingFace
    dataset's 'audio' column with decode=False.

    Parameters
    ----------
    audio_bytes  : bytes
        Raw FLAC or WAV bytes as stored in the HuggingFace Parquet file.
    source_label : str
        Human-readable identifier for error messages (e.g. the file path).

    Returns
    -------
    np.ndarray, shape (36,), dtype float64

    Raises
    ------
    RuntimeError  if the bytes cannot be decoded by soundfile.
    ValueError    if the clip is too short or has non-finite features.
    """
    try:
        audio, sr = sf.read(io.BytesIO(audio_bytes))
    except Exception as exc:
        raise RuntimeError(
            f"Could not decode audio bytes for '{source_label}': {exc}"
        ) from exc

    audio = np.array(audio, dtype=np.float32)

    # Ensure mono (soundfile may return (n, 2) for stereo)
    if audio.ndim == 2:
        audio = np.mean(audio, axis=1)

    return _extract_from_array(audio, sr)


# ---------------------------------------------------------------------------
# Quick self-test when run directly
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import sys
    print(f"Feature dimension : {FEATURE_DIM}")
    print(f"Feature names     : {FEATURE_NAMES}")
    print("\nModule imported successfully.  Pass an audio filepath as an argument")
    print("to test extraction:\n  python -m ml.data_processing.feature_extraction <path>")

    if len(sys.argv) > 1:
        path = sys.argv[1]
        print(f"\nExtracting features from: {path}")
        vec = extract_features(path)
        print(f"Feature vector shape : {vec.shape}")
        print(f"Min / Max / Mean     : {vec.min():.4f} / {vec.max():.4f} / {vec.mean():.4f}")
        print(f"All finite           : {np.all(np.isfinite(vec))}")
        for name, val in zip(FEATURE_NAMES, vec):
            print(f"  {name:<30} : {val:>12.6f}")
