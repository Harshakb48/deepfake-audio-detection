import os

import librosa
import numpy as np
from joblib import load

MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'models', 'rf_model.joblib')
N_MFCC = 13


def extract_features(file_path, n_mfcc=N_MFCC):
    """Mean MFCC vector. Shared by the web app and the training script."""
    audio, sample_rate = librosa.load(file_path, sr=None, mono=True)
    if audio.size == 0:
        raise ValueError("Audio file is empty.")
    mfccs = librosa.feature.mfcc(y=audio, sr=sample_rate, n_mfcc=n_mfcc)
    return np.mean(mfccs.T, axis=0)


_model = None


def load_model(path=MODEL_PATH):
    global _model
    if _model is None:
        if not os.path.exists(path):
            raise FileNotFoundError(
                "Model file not found at models/rf_model.joblib. "
                "Train it first: python scripts/train_final.py --data_root <dataset>"
            )
        _model = load(path)
    return _model


def predict(file_path):
    model = load_model()
    features = extract_features(file_path)

    if hasattr(model, 'predict_proba'):
        proba = model.predict_proba([features])[0]
        classes = list(model.classes_)
        # probability of class 1 (fake); look it up instead of assuming column order
        prob = float(proba[classes.index(1)]) if 1 in classes else 0.0
    else:
        prob = float(model.predict([features])[0])

    label = 'Fake' if prob >= 0.5 else 'Real'
    confidence = prob if prob >= 0.5 else 1 - prob
    return {'label': label, 'score': float(prob), 'confidence': float(confidence)}
