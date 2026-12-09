# scripts/train_final.py
import os
from pathlib import Path
from glob import glob
import argparse
import librosa
import numpy as np
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from joblib import dump
from tqdm import tqdm

ALLOWED_EXT = ('.wav', '.mp3', '.flac', '.ogg')

def extract_features(file_path, n_mfcc=13):
    try:
        audio, sr = librosa.load(file_path, sr=None, mono=True)
        mfccs = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=n_mfcc)
        return np.mean(mfccs.T, axis=0)
    except Exception as e:
        print(f"[WARN] Could not load {file_path}: {e}")
        return None

def gather_training_files(data_root: str):
    """
    Find audio files under data_root that belong to training splits.
    We search for any file path containing a directory named 'train' or 'training'
    and for which a path component equals (or contains) 'real' or 'fake'.
    """
    data_root = Path(data_root)
    files = []
    for ext in ALLOWED_EXT:
        # recursive glob all audio files
        for p in data_root.rglob(f'*{ext}'):
            parts = [pp.lower() for pp in p.parts]
            # must belong to a training split
            if not any('train' in part for part in parts):
                continue
            # require a 'real' or 'fake' in its ancestor folders (or siblings)
            if any('real' in part for part in parts):
                files.append((str(p), 0))  # label 0 -> real
            elif any('fake' in part for part in parts):
                files.append((str(p), 1))  # label 1 -> fake
            else:
                # not labeled by folder name; skip for now
                continue
    return files

def build_features_label_list(file_label_pairs, n_mfcc=13, max_files=None):
    X = []
    y = []
    skipped = 0
    total = len(file_label_pairs) if max_files is None else min(len(file_label_pairs), max_files)
    for i, (fp, label) in enumerate(tqdm(file_label_pairs[:max_files] if max_files else file_label_pairs, desc="Files")):
        feat = extract_features(fp, n_mfcc=n_mfcc)
        if feat is None:
            skipped += 1
            continue
        X.append(feat)
        y.append(label)
    return np.array(X), np.array(y), skipped, total

def train_and_save(X, y, out_path, n_estimators=200, test_size=0.2, random_state=42):
    if len(X) == 0:
        raise SystemExit("No training features available. Aborting.")
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, stratify=y, random_state=random_state)
    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('clf', RandomForestClassifier(n_estimators=n_estimators, n_jobs=-1, random_state=random_state))
    ])
    print("Training model (this may take a while)...")
    pipeline.fit(X_train, y_train)
    print("Evaluating on test set...")
    y_pred = pipeline.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("Classification report:")
    print(classification_report(y_test, y_pred))
    print("Confusion matrix:")
    print(confusion_matrix(y_test, y_pred))
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    dump(pipeline, out_path)
    print(f"Model saved to: {out_path}")

def parse_args():
    p = argparse.ArgumentParser(description="Train RF on dataset structured with real/fake folders under training/")
    p.add_argument('--data_root', default='data', help='Root data folder')
    p.add_argument('--out', default='models/rf_model.joblib', help='Path to save trained model')
    p.add_argument('--n_mfcc', type=int, default=13, help='Number of MFCC coefficients')
    p.add_argument('--max_files', type=int, default=0, help='Limit number of files used overall (0 = all)')
    p.add_argument('--n_estimators', type=int, default=200, help='RandomForest n_estimators')
    p.add_argument('--min_label_coverage', type=float, default=0.7, help='Minimum fraction of files auto-labeled required to proceed')
    return p.parse_args()

def main():
    args = parse_args()
    print("Scanning dataset and gathering labeled training files...")
    pairs = gather_training_files(args.data_root)
    if not pairs:
        raise SystemExit("No labeled training files found (looked for 'train' and 'real'/'fake' in paths). Check your dataset structure.")
    total_files = len(pairs)
    # show counts
    n_real = sum(1 for _, lbl in pairs if lbl == 0)
    n_fake = sum(1 for _, lbl in pairs if lbl == 1)
    print(f"Found {total_files} labeled training files: {n_real} real, {n_fake} fake")

    max_files = args.max_files if args.max_files > 0 else None
    X, y, skipped, total_checked = build_features_label_list(pairs, n_mfcc=args.n_mfcc, max_files=max_files)
    used = len(X)
    coverage = used / (total_checked if total_checked > 0 else 1)
    print(f"Extracted features from {used}/{total_checked} files (skipped {skipped} due to load errors).")
    if coverage < args.min_label_coverage:
        print(f"[ERROR] Label coverage too low ({coverage*100:.1f}% < {args.min_label_coverage*100:.0f}%).")
        print("This likely means many files were not found under folders named 'real' or 'fake'.")
        raise SystemExit("Aborting due to low label coverage. Inspect file layout or run sample_filenames.py and paste samples here.")
    # train
    train_and_save(X, y, args.out, n_estimators=args.n_estimators)

if __name__ == '__main__':
    main()
