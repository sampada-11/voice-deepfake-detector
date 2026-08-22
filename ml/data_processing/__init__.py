"""
data_processing sub-package.

Responsibilities
----------------
feature_extraction.py
    Defines extract_features(filepath) which loads a single audio file,
    computes handcrafted acoustic features (MFCCs, spectral centroid, ZCR,
    spectral rolloff, chroma, RMS energy) and returns a 1-D NumPy array.

build_dataset.py
    Walks the data/ directory, calls extract_features() on every file,
    attaches the ground-truth label (0 = real, 1 = fake), and writes the
    complete feature matrix to a CSV file that train.py consumes.
"""
