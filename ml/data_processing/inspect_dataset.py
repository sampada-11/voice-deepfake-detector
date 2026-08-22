"""
inspect_dataset.py
==================
Responsibility
--------------
Inspect the SpeechAntiSpoofingBenchmarks/DeepVoice dataset and produce a
concise structured report — class counts, schema, audio properties, duration
statistics, and fake speaker-conversion pairs.

Does NOT:
  - Export or save any audio files to disk
  - Build a feature CSV
  - Train any model
  - Touch app.py or the frontend

Usage
-----
    python -m ml.data_processing.inspect_dataset

Dependencies
------------
    datasets  >= 5.0.0
    soundfile >= 0.12  (for manual FLAC byte decoding — avoids torchcodec)
    numpy

Note on datasets 5.0.1
-----------------------
Datasets 5.0 changed the default audio backend to torchcodec.  To avoid that
dependency we load the dataset with decode=False (raw bytes) and manually
decode each audio column with soundfile via io.BytesIO.
"""

import io
import json
import statistics
import sys
from collections import Counter

# Force UTF-8 output on Windows (avoids cp1252 UnicodeEncodeError)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

import numpy as np
import soundfile as sf
from datasets import load_dataset

# ── Constants ─────────────────────────────────────────────────────────────────

DATASET_ID   = "SpeechAntiSpoofingBenchmarks/DeepVoice"
SPLIT        = "test"          # Only split available in this dataset
N_DISPLAY    = 10              # Number of sample rows to display per class
LABEL_REAL   = 0               # bonafide
LABEL_FAKE   = 1               # spoof
SEED         = 42              # Deterministic sampling

SEP_THICK = "=" * 72
SEP_THIN  = "-" * 72


# ── Helpers ───────────────────────────────────────────────────────────────────

def parse_notes(notes_str: str) -> dict:
    """Safely parse the JSON notes field; return empty dict on failure."""
    try:
        return json.loads(notes_str) if notes_str else {}
    except (json.JSONDecodeError, TypeError):
        return {}


def fmt_duration(seconds: float) -> str:
    return f"{seconds:.3f}s"


def print_section(title: str):
    print(f"\n{SEP_THICK}")
    print(f"  {title}")
    print(SEP_THICK)


def decode_audio(sample: dict) -> tuple:
    """Decode raw FLAC/WAV bytes from audio column (decode=False mode).

    Returns (np.ndarray, sample_rate_int).
    With decode=False the 'audio' column contains {'bytes': bytes, 'path': str}.
    """
    audio_field = sample["audio"]
    raw_bytes   = audio_field.get("bytes")  # bytes object
    if raw_bytes:
        arr, sr = sf.read(io.BytesIO(raw_bytes))
    else:
        # Fallback: path-based (unlikely in this dataset)
        arr, sr = sf.read(audio_field["path"])
    return np.array(arr, dtype=np.float32), int(sr)


def print_sample_row(idx: int, sample: dict):
    """Print a single sample's inspection summary."""
    arr, sr    = decode_audio(sample)
    n_samples  = len(arr)
    duration   = n_samples / sr
    label_val  = sample["label"]
    label_name = "bonafide (REAL)" if label_val == LABEL_REAL else "spoof (FAKE)"
    notes      = parse_notes(sample.get("notes", ""))
    stem       = notes.get("source_stem", "N/A")
    ch_str     = "mono" if arr.ndim == 1 else f"stereo ({arr.shape[1]}ch)"

    print(f"  [{idx:>4}] path        : {sample['path']}")
    print(f"         label       : {label_val} -> {label_name}")
    print(f"         source_stem : {stem}")
    print(f"         sample_rate : {sr} Hz")
    print(f"         n_samples   : {n_samples}")
    print(f"         duration    : {fmt_duration(duration)}")
    print(f"         channels    : {ch_str}")
    print(f"         array shape : {arr.shape}")
    print(SEP_THIN)


# ── Main inspection routine ───────────────────────────────────────────────────

def main():
    print(SEP_THICK)
    print("  DEEP-VOICE Dataset Inspector")
    print(f"  Dataset : {DATASET_ID}")
    print(f"  Split   : {SPLIT}")
    print(SEP_THICK)

    # ── 1. Load dataset ───────────────────────────────────────────────────────
    # datasets 5.0 changed the audio backend to torchcodec.  We avoid that
    # by casting the audio column to decode=False and decoding bytes ourselves
    # via soundfile + io.BytesIO (see decode_audio() above).
    from datasets import Audio
    print("\nLoading dataset (using local cache)...")
    ds = load_dataset(DATASET_ID, split=SPLIT)
    ds = ds.cast_column("audio", Audio(sampling_rate=16000, decode=False))
    print("Dataset loaded. Audio will be decoded manually with soundfile.")

    # ── 2. Total samples ─────────────────────────────────────────────────────
    print_section("1. OVERVIEW")
    total = len(ds)
    print(f"  Total samples  : {total}")
    print(f"  Available splits in this packaging: test only (all 5 053 samples)")

    # ── 3. Schema / columns ──────────────────────────────────────────────────
    print_section("2. SCHEMA / COLUMNS")
    for col_name, col_type in ds.features.items():
        print(f"  {col_name:<12} : {col_type}")

    # ── 4. Class counts ──────────────────────────────────────────────────────
    print_section("3. CLASS COUNTS")
    labels      = ds["label"]
    real_count  = labels.count(LABEL_REAL)
    fake_count  = labels.count(LABEL_FAKE)
    label_names = ds.features["label"].names if hasattr(ds.features["label"], "names") else ["bonafide", "spoof"]
    print(f"  Label names    : {label_names}")
    print(f"  bonafide (0)   : {real_count:>5} samples  ({real_count/total*100:.1f}%)")
    print(f"  spoof    (1)   : {fake_count:>5} samples  ({fake_count/total*100:.1f}%)")
    print(f"  Imbalance ratio: {fake_count/real_count:.1f}:1  (fake:real)")

    # ── Collect all indices by class (deterministic) ──────────────────────────
    real_indices = [i for i, l in enumerate(labels) if l == LABEL_REAL]
    fake_indices = [i for i, l in enumerate(labels) if l == LABEL_FAKE]

    # Deterministic sample selection — evenly spaced across each class
    def pick_evenly(indices, n):
        step = max(1, len(indices) // n)
        return [indices[i * step] for i in range(min(n, len(indices)))]

    real_display = pick_evenly(real_indices, N_DISPLAY)
    fake_display = pick_evenly(fake_indices, N_DISPLAY)

    # ── 5. Representative REAL samples ───────────────────────────────────────
    print_section(f"4. REPRESENTATIVE REAL (bonafide) SAMPLES  — {N_DISPLAY} shown")
    for rank, idx in enumerate(real_display, 1):
        print(f"\n  --- Real sample #{rank} (dataset index {idx}) ---")
        print_sample_row(idx, ds[idx])

    # ── 6. Representative FAKE samples ───────────────────────────────────────
    print_section(f"5. REPRESENTATIVE FAKE (spoof) SAMPLES  — {N_DISPLAY} shown")
    for rank, idx in enumerate(fake_display, 1):
        print(f"\n  --- Fake sample #{rank} (dataset index {idx}) ---")
        print_sample_row(idx, ds[idx])

    # ── Full pass: collect stats without writing audio ────────────────────────
    print_section("6. FULL-DATASET AUDIO PROPERTY AUDIT")
    print("  Scanning all samples (no files are written)…")

    real_durations  = []
    fake_durations  = []
    sample_rates    = Counter()
    channel_counts  = Counter()
    fake_stems      = Counter()

    for i, sample in enumerate(ds):
        arr, sr = decode_audio(sample)
        dur     = len(arr) / sr
        label   = sample["label"]
        notes   = parse_notes(sample.get("notes", ""))
        stem    = notes.get("source_stem", "UNKNOWN")
        ch      = "mono" if arr.ndim == 1 else f"stereo-{arr.shape[1]}"

        sample_rates[sr] += 1
        channel_counts[ch] += 1

        if label == LABEL_REAL:
            real_durations.append(dur)
        else:
            fake_durations.append(dur)
            fake_stems[stem] += 1

        if (i + 1) % 500 == 0:
            print(f"    ... scanned {i+1}/{total}")

    print(f"  Scan complete — {total} samples processed.")

    # ── 11 & 12. Sampling rate + channel consistency ──────────────────────────
    print_section("7. SAMPLING RATE CONSISTENCY")
    for sr_val, count in sorted(sample_rates.items()):
        flag = "OK" if sr_val == 16000 else "!! UNEXPECTED"
        print(f"  {sr_val:>6} Hz : {count:>5} samples  [{flag}]")

    print_section("8. CHANNEL (MONO/STEREO) CONSISTENCY")
    for ch_type, count in sorted(channel_counts.items()):
        flag = "OK" if ch_type == "mono" else "!! NOT MONO"
        print(f"  {ch_type:<12} : {count:>5} samples  [{flag}]")

    # ── 13. Duration statistics ───────────────────────────────────────────────
    def dur_stats(durations: list, label: str):
        if not durations:
            print(f"  {label}: no samples")
            return
        arr = durations
        print(f"\n  {label} ({len(arr)} samples):")
        print(f"    Min    : {fmt_duration(min(arr))}")
        print(f"    Max    : {fmt_duration(max(arr))}")
        print(f"    Mean   : {fmt_duration(statistics.mean(arr))}")
        print(f"    Median : {fmt_duration(statistics.median(arr))}")
        print(f"    Stdev  : {fmt_duration(statistics.stdev(arr)) if len(arr) > 1 else 'N/A'}")

    print_section("9. DURATION STATISTICS (seconds)")
    dur_stats(real_durations, "REAL (bonafide)")
    dur_stats(fake_durations, "FAKE (spoof)")

    # ── 9 & 10. Unique fake source_stem values ────────────────────────────────
    print_section("10. FAKE CONVERSION PAIRS  (source_stem analysis)")
    print(f"  Unique source_stem values in FAKE samples : {len(fake_stems)}")
    print(f"\n  Top 20 most frequent conversion pairs:")
    print(f"  {'source_stem':<40}  {'count':>6}")
    print(f"  {'-'*40}  {'------':>6}")
    for stem, cnt in fake_stems.most_common(20):
        print(f"  {stem:<40}  {cnt:>6}")

    # ── Summary ───────────────────────────────────────────────────────────────
    print_section("SUMMARY")
    print(f"  Total samples            : {total}")
    print(f"  REAL (bonafide)          : {real_count}  ({real_count/total*100:.1f}%)")
    print(f"  FAKE (spoof)             : {fake_count}  ({fake_count/total*100:.1f}%)")
    print(f"  Unique sample rates      : {list(sample_rates.keys())}")
    print(f"  Unique channel types     : {list(channel_counts.keys())}")
    print(f"  Unique fake conversions  : {len(fake_stems)}")
    all_sr_16k   = all(sr == 16000 for sr in sample_rates)
    all_mono     = all(ch == "mono" for ch in channel_counts)
    print(f"  All audio is 16 kHz      : {'YES [OK]' if all_sr_16k else 'NO [!!]'}")
    print(f"  All audio is mono        : {'YES [OK]' if all_mono else 'NO [!!]'}")

    # Class imbalance advisory
    ratio = fake_count / real_count
    print(f"\n  [!!] Class imbalance ratio: {ratio:.1f}:1 (fake:real)")
    print("       Use class_weight='balanced' or stratified sampling in train.py")
    print(f"\n{SEP_THICK}")
    print("  Inspection complete. No files were written.")
    print(SEP_THICK)


if __name__ == "__main__":
    main()
