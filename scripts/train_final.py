# scripts/train_final.py
"""Train the RandomForest deepfake-audio classifier.

Expected dataset layout (any depth), e.g. the "Fake-or-Real" (FoR) dataset:
    data/for-original/training/real/*.wav
    data/for-original/training/fake/*.wav
A file is used when a folder below --data_root is named 'train'/'training'
and a folder is named 'real' or 'fake'.
"""
import argparse
import os
import random
import sys
from pathlib import Path

import numpy as np
from joblib import dump
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from tqdm import tqdm

# make `app` importable and reuse the exact feature extractor used at inference time
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from app.ml import extract_features as _extract  # noqa: E402

ALLOWED_EXT = {'.wav', '.mp3', '.flac', '.ogg'}
TRAIN_DIRS = {'train', 'training'}


def extract_features(file_path, n_mfcc=13):
    try:
        return _extract(file_path, n_mfcc=n_mfcc)
    except Exception as e:
        print(f"[WARN] Could not load {file_path}: {e}")
        return None


def gather_training_files(data_root):
    """Return [(path, label)] with label 0=real, 1=fake.

    Only folder names *below* data_root are inspected and they must match exactly,
    so a parent folder such as 'deepfake-audio-detection' can't mislabel files.
    """
    data_root = Path(data_root)
    files = []
    for p in data_root.rglob('*'):
        if not p.is_file() or p.suffix.lower() not in ALLOWED_EXT:
            continue
        folders = [x.lower() for x in p.relative_to(data_root).parts[:-1]]
        if not any(f in TRAIN_DIRS for f in folders):
            continue
        if 'real' in folders:
            files.append((str(p), 0))
        elif 'fake' in folders:
            files.append((str(p), 1))
    return files


def build_features_label_list(pairs, n_mfcc=13, max_files=None, seed=42):
    pairs = list(pairs)
    random.Random(seed).shuffle(pairs)  # so --max_files keeps both classes
    total = len(pairs) if max_files is None else min(len(pairs), max_files)
    pairs = pairs[:total]
    X, y, skipped = [], [], 0
    for fp, label in tqdm(pairs, desc="Files"):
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
    if len(set(y)) < 2:
        raise SystemExit("Need both real and fake samples to train.")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, stratify=y, random_state=random_state)
    pipeline = Pipeline([
        ('scaler', StandardScaler()),
        ('clf', RandomForestClassifier(n_estimators=n_estimators, n_jobs=-1, random_state=random_state)),
    ])
    print("Training model (this may take a while)...")
    pipeline.fit(X_train, y_train)
    y_pred = pipeline.predict(X_test)
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print(classification_report(y_test, y_pred, target_names=['real', 'fake']))
    print("Confusion matrix:\n", confusion_matrix(y_test, y_pred))
    out_dir = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(out_dir, exist_ok=True)
    dump(pipeline, out_path)
    print(f"Model saved to: {out_path}")


def parse_args():
    p = argparse.ArgumentParser(description="Train RF on a dataset with real/fake folders under training/")
    p.add_argument('--data_root', default='data', help='Root data folder')
    p.add_argument('--out', default=str(ROOT / 'models' / 'rf_model.joblib'), help='Where to save the model')
    p.add_argument('--n_mfcc', type=int, default=13, help='Number of MFCC coefficients (keep 13: the app uses 13)')
    p.add_argument('--max_files', type=int, default=0, help='Limit number of files used (0 = all)')
    p.add_argument('--n_estimators', type=int, default=200)
    p.add_argument('--min_label_coverage', type=float, default=0.7,
                   help='Minimum fraction of files that must load successfully')
    return p.parse_args()


def main():
    args = parse_args()
    print("Scanning dataset...")
    pairs = gather_training_files(args.data_root)
    if not pairs:
        raise SystemExit("No labeled training files found (need folders named train/training and real/fake "
                         f"under '{args.data_root}').")
    n_real = sum(1 for _, l in pairs if l == 0)
    print(f"Found {len(pairs)} labeled training files: {n_real} real, {len(pairs) - n_real} fake")

    X, y, skipped, total = build_features_label_list(
        pairs, n_mfcc=args.n_mfcc, max_files=args.max_files or None)
    coverage = len(X) / max(total, 1)
    print(f"Extracted features from {len(X)}/{total} files (skipped {skipped}).")
    if coverage < args.min_label_coverage:
        raise SystemExit(f"Only {coverage*100:.1f}% of files loaded; aborting. Check your audio files.")
    train_and_save(X, y, args.out, n_estimators=args.n_estimators)


if __name__ == '__main__':
    main()
