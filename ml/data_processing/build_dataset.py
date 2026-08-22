"""
build_dataset.py
================
Project : Detection of AI-Generated Voice Using Acoustic Features
          and Classical Machine Learning

Responsibility
--------------
Load the DEEP-VOICE dataset from HuggingFace, create a balanced
1,256-sample feature dataset, and save it to:

    data/features.csv          -- feature matrix (36 cols) + metadata cols
    data/dataset_metadata.json -- provenance / reproducibility record

Pipeline
--------
SpeechAntiSpoofingBenchmarks/DeepVoice (HuggingFace)
    |
    |- All 628 REAL (bonafide) samples
    |- 628 FAKE (spoof) samples  <-- deterministically sampled, seed=42
    |
    v
For each sample:
    - Decode raw audio bytes (decode=False; no torchcodec required)
    - Call extract_features_from_bytes()  -> 36-dim numpy vector
    - Record label, path, source_stem, duration
    |
    v
pandas DataFrame
    - columns: [feature_0 ... feature_35 | label | path | source_stem | duration]
    |
    v
data/features.csv  +  data/dataset_metadata.json

Important notes
---------------
- NO train/test splitting here.  That is train.py's responsibility.
- NO audio files are written to disk.  Bytes are decoded in-memory.
- Random seed 42 is used for FAKE sample selection.
- Labels come from the HuggingFace dataset field, NOT from filenames.
  REAL (bonafide) -> 0
  FAKE (spoof)    -> 1

Usage
-----
    python -m ml.data_processing.build_dataset

Dependencies
------------
    datasets  >= 5.0.0    (HuggingFace)
    soundfile >= 0.12
    librosa   >= 1.0
    numpy
    pandas
"""

import io
import json
import os
import random
import sys
from datetime import datetime, timezone

import numpy as np
import pandas as pd
import soundfile as sf
from datasets import Audio, load_dataset

from ml.data_processing.feature_extraction import (
    FEATURE_DIM,
    FEATURE_NAMES,
    TARGET_SR,
    MIN_DURATION,
    extract_features_from_bytes,
)

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

DATASET_ID    = "SpeechAntiSpoofingBenchmarks/DeepVoice"
SPLIT         = "test"          # Only split available in this HF packaging

RANDOM_SEED   = 42              # Fixed seed for reproducibility
N_REAL        = 628             # Use ALL real samples
N_FAKE        = 628             # Match real count for balanced dataset

LABEL_REAL    = 0               # bonafide
LABEL_FAKE    = 1               # spoof (RVC-generated)

OUTPUT_DIR    = "data"
FEATURES_CSV  = os.path.join(OUTPUT_DIR, "features.csv")
METADATA_JSON = os.path.join(OUTPUT_DIR, "dataset_metadata.json")

LOG_EVERY     = 50              # Print progress every N samples


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def parse_notes(notes_str: str) -> dict:
    """Safely parse the JSON 'notes' field from the HF dataset row."""
    try:
        return json.loads(notes_str) if notes_str else {}
    except (json.JSONDecodeError, TypeError):
        return {}


def process_sample(sample: dict, idx_in_hf: int) -> dict | None:
    """Extract features from one HF dataset row.

    Parameters
    ----------
    sample     : HF dataset row (audio decode=False, so audio is raw bytes)
    idx_in_hf  : integer index into the full HF dataset (for logging)

    Returns
    -------
    dict with keys: feature_00..feature_35, label, path, source_stem, duration
    Returns None on failure (caller logs the error).
    """
    audio_field = sample["audio"]          # {'bytes': bytes, 'path': str}
    raw_bytes   = audio_field.get("bytes")
    hf_path     = sample.get("path", "unknown")
    label       = sample["label"]          # 0 = bonafide, 1 = spoof
    notes       = parse_notes(sample.get("notes", ""))
    source_stem = notes.get("source_stem", "")

    # Compute duration from raw bytes without decoding fully
    try:
        arr_check, sr_check = sf.read(io.BytesIO(raw_bytes))
        duration = len(arr_check) / sr_check
    except Exception:
        duration = float("nan")

    # Extract features
    features = extract_features_from_bytes(raw_bytes, source_label=hf_path)

    row = {}
    for feat_name, feat_val in zip(FEATURE_NAMES, features):
        row[feat_name] = feat_val
    row["label"]       = int(label)
    row["path"]        = hf_path
    row["source_stem"] = source_stem
    row["duration"]    = round(duration, 4)

    return row


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    # Force UTF-8 output on Windows
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")

    sep = "=" * 68

    print(sep)
    print("  DEEP-VOICE Feature Dataset Builder")
    print(f"  Dataset  : {DATASET_ID}")
    print(f"  Target   : {N_REAL} REAL + {N_FAKE} FAKE = {N_REAL + N_FAKE} total")
    print(f"  Seed     : {RANDOM_SEED}")
    print(f"  Features : {FEATURE_DIM}")
    print(sep)

    # ── Step 1: Load dataset (from local HF cache) ────────────────────────────
    print("\n[1/5] Loading dataset from cache...")
    ds = load_dataset(DATASET_ID, split=SPLIT)
    ds = ds.cast_column("audio", Audio(sampling_rate=TARGET_SR, decode=False))
    print(f"      Loaded {len(ds)} samples.")

    # ── Step 2: Separate indices by class ─────────────────────────────────────
    print("\n[2/5] Separating classes and selecting samples...")
    labels = ds["label"]

    real_indices = sorted([i for i, l in enumerate(labels) if l == LABEL_REAL])
    fake_indices = sorted([i for i, l in enumerate(labels) if l == LABEL_FAKE])

    print(f"      REAL (bonafide) available : {len(real_indices)}")
    print(f"      FAKE (spoof)    available : {len(fake_indices)}")

    # Use ALL real samples
    selected_real = real_indices[:]

    # Deterministically select N_FAKE fake samples
    rng = random.Random(RANDOM_SEED)
    selected_fake = rng.sample(fake_indices, k=N_FAKE)
    selected_fake.sort()   # sort for reproducibility of order

    total_selected = len(selected_real) + len(selected_fake)
    print(f"      Selected REAL : {len(selected_real)}")
    print(f"      Selected FAKE : {len(selected_fake)}")
    print(f"      Total         : {total_selected}")

    # ── Step 3: Feature extraction loop ──────────────────────────────────────
    print(f"\n[3/5] Extracting features (progress every {LOG_EVERY} samples)...")
    print(f"      Output columns : {FEATURE_DIM} features + 4 metadata cols")

    rows         = []
    failed       = []
    processed    = 0

    # Process REAL then FAKE (order preserved for clarity; shuffled in train.py)
    work_list = [("REAL", idx) for idx in selected_real] + \
                [("FAKE", idx) for idx in selected_fake]

    total_work = len(work_list)

    for seq_num, (class_str, hf_idx) in enumerate(work_list, start=1):
        if seq_num == 1 or seq_num % LOG_EVERY == 0 or seq_num == total_work:
            print(f"      Processing {seq_num}/{total_work}  "
                  f"[{class_str}  HF-idx={hf_idx}]")

        try:
            sample = ds[hf_idx]
            row    = process_sample(sample, hf_idx)
            rows.append(row)
            processed += 1
        except Exception as exc:
            hf_path = ds[hf_idx].get("path", f"index-{hf_idx}")
            print(f"      [FAIL] Sample {seq_num}/{total_work}  "
                  f"path={hf_path!r}  error={exc}")
            failed.append({
                "seq_num":  seq_num,
                "hf_index": hf_idx,
                "class":    class_str,
                "path":     hf_path,
                "error":    str(exc),
            })

    print(f"\n      Extraction done: {processed} succeeded, {len(failed)} failed.")

    if not rows:
        print("\n[ERROR] No samples were successfully processed. Aborting.")
        sys.exit(1)

    # ── Step 4: Build DataFrame and validate ──────────────────────────────────
    print("\n[4/5] Building and validating DataFrame...")
    df = pd.DataFrame(rows)

    # Column order: features first, then metadata
    meta_cols    = ["label", "path", "source_stem", "duration"]
    feature_cols = FEATURE_NAMES
    df = df[feature_cols + meta_cols]

    # Validation checks
    real_count = int((df["label"] == LABEL_REAL).sum())
    fake_count = int((df["label"] == LABEL_FAKE).sum())

    assert set(df.columns[:FEATURE_DIM]) == set(feature_cols), \
        "Feature column mismatch!"
    assert df[feature_cols].shape[1] == FEATURE_DIM, \
        f"Expected {FEATURE_DIM} feature columns, got {df[feature_cols].shape[1]}"

    nan_count = int(df[feature_cols].isnull().sum().sum())
    inf_count = int(np.isinf(df[feature_cols].values).sum())

    print(f"      Shape          : {df.shape}")
    print(f"      REAL rows      : {real_count}")
    print(f"      FAKE rows      : {fake_count}")
    print(f"      Feature cols   : {FEATURE_DIM}")
    print(f"      NaN values     : {nan_count}")
    print(f"      Inf values     : {inf_count}")

    if nan_count > 0 or inf_count > 0:
        print("      [WARNING] Non-finite values detected in feature matrix!")

    # ── Step 5: Save outputs ──────────────────────────────────────────────────
    print(f"\n[5/5] Saving outputs...")

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # Save features CSV
    df.to_csv(FEATURES_CSV, index=False)
    csv_size_kb = os.path.getsize(FEATURES_CSV) / 1024
    print(f"      Saved : {FEATURES_CSV}  ({csv_size_kb:.1f} KB)")

    # Build and save metadata JSON
    metadata = {
        "created_at":           datetime.now(timezone.utc).isoformat(),
        "dataset_id":           DATASET_ID,
        "dataset_split":        SPLIT,
        "random_seed":          RANDOM_SEED,
        "total_samples":        len(df),
        "real_count":           real_count,
        "fake_count":           fake_count,
        "failed_count":         len(failed),
        "feature_count":        FEATURE_DIM,
        "feature_names":        FEATURE_NAMES,
        "target_sample_rate_hz": TARGET_SR,
        "min_duration_seconds": MIN_DURATION,
        "label_map":            {"real_bonafide": LABEL_REAL,
                                 "fake_spoof":    LABEL_FAKE},
        "nan_in_features":      nan_count,
        "inf_in_features":      inf_count,
        "failed_samples":       failed,
    }

    with open(METADATA_JSON, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)
    print(f"      Saved : {METADATA_JSON}")

    # ── Final summary ─────────────────────────────────────────────────────────
    print(f"\n{sep}")
    print("  BUILD COMPLETE")
    print(sep)
    print(f"  Successful samples : {processed}")
    print(f"  Failed samples     : {len(failed)}")
    print(f"  REAL (label=0)     : {real_count}")
    print(f"  FAKE (label=1)     : {fake_count}")
    print(f"  Feature columns    : {FEATURE_DIM}")
    print(f"  NaN / Inf values   : {nan_count} / {inf_count}")
    print(f"  features.csv       : {os.path.abspath(FEATURES_CSV)}")
    print(f"  dataset_metadata   : {os.path.abspath(METADATA_JSON)}")
    if failed:
        print(f"\n  [!!] {len(failed)} samples failed - see dataset_metadata.json for details.")
    print(sep)


if __name__ == "__main__":
    main()
