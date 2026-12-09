# scripts/test_model_predict.py
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # project root

from app.ml import load_model, extract_features, predict

# usage: python scripts/test_model_predict.py path/to/audio.wav
sample_audio = sys.argv[1] if len(sys.argv) > 1 else "app/static/uploads/real1.wav"

try:
    load_model()
    print("Model loaded OK.")
except Exception as e:
    print("Model load error:", e)
    sys.exit(1)

try:
    print("Feature vector shape:", extract_features(sample_audio).shape)
    print("Prediction result:", predict(sample_audio))
except Exception as e:
    print("Prediction failed:", e)
    sys.exit(1)
