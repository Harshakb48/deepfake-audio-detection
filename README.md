# Deepfake Audio Detection

A Flask application that analyzes audio and classifies it as real or fake using MFCC features and a trained Random Forest model.

## Requirements

- Python 3.11 (recommended; deployment is configured for 3.11)
- The trained model at `models/rf_model.joblib` (included because predictions require it)

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/run.py
```

The app listens on `http://127.0.0.1:5000` by default. Set `SECRET_KEY` to a private, random value in the deployment environment. `HOST`, `PORT`, and `FLASK_DEBUG` can also be configured with environment variables. Do not commit `.env` files or real credentials.

## Model

Predictions load `models/rf_model.joblib`. The model is tracked in this repository; do not remove it or add it to `.gitignore`. To retrain it, prepare a dataset with `training/real/*.wav` and `training/fake/*.wav` directories and run:

```bash
python scripts/train_final.py --data_root path/to/data
```

## Deployment

The root `Procfile` starts the Flask application with Gunicorn. `render.yaml` installs `requirements.txt`, starts the same WSGI application, and generates `SECRET_KEY` through the hosting provider.
