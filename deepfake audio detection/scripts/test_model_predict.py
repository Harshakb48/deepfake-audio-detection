# scripts/test_model_predict.py

# scripts/test_model_predict.py
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))  # add project root to path

from app.ml import load_model, extract_features, predict
import sys

MODEL_PATH = None  # leave None to use default path in app.ml

# quick sanity-load
try:
    m = load_model()   # will raise if file not found or load fails
    print("Model loaded OK.")
except Exception as e:
    print("Model load error:", e)
    sys.exit(1)

# test on a sample audio file; change path to one of your files
sample_audio = "data/for-original/testing/fake/file1.wav"  # or path to any wav you have
try:
    features = extract_features(sample_audio)
    print("Extracted feature vector shape:", features.shape)
    res = predict(sample_audio)
    print("Prediction result:", res)
except Exception as e:
    print("Prediction failed:", e)
