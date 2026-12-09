import librosa
import numpy as np
from joblib import load
import os

# model path (you will save model to models/rf_model.joblib later)
MODEL_PATH = os.path.join(os.path.dirname(__file__), '..', 'models', 'rf_model.joblib')

def extract_features(file_path):
    audio, sample_rate = librosa.load(file_path, sr=None)
    mfccs = librosa.feature.mfcc(y=audio, sr=sample_rate, n_mfcc=13)
    return np.mean(mfccs.T, axis=0)

_model = None

def load_model(path=MODEL_PATH):
    global _model
    if _model is None:
        if os.path.exists(path):
            _model = load(path)
        else:
            raise FileNotFoundError(f"Model file not found at {path}. Train and save the model first.")
    return _model

def predict(file_path):
    model = load_model()
    features = extract_features(file_path)
    if hasattr(model, 'predict_proba'):
        prob = model.predict_proba([features])[0][1]  # probability of class 1 (fake)
    else:
        pred = model.predict([features])[0]
        prob = float(pred)

    label = 'Fake' if prob >= 0.5 else 'Real'
    confidence = prob if prob >= 0.5 else 1 - prob
    return {'label': label, 'score': float(prob), 'confidence': float(confidence)}
