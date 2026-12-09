# 🎙️ Deepfake Audio Detection System

An AI-powered web application that analyzes audio files and predicts whether the audio is **Real or Fake** using Machine Learning.

🌐 **Live Demo:** [Deepfake Audio Detection – Try the Application](https://deepfake-audio-detection-nc6s.onrender.com/about)

💻 **GitHub Repository:** [Harshakb48/deepfake-audio-detection](https://github.com/Harshakb48/deepfake-audio-detection)

---

## 📌 Project Overview

The Deepfake Audio Detection System is designed to identify AI-generated or manipulated audio recordings.

With the increasing use of artificial intelligence to generate realistic voices, distinguishing between genuine and fake audio has become challenging.

This project uses audio feature extraction and a Random Forest machine learning model to analyze uploaded audio and classify it as Real or Fake.

## 🎯 Objectives

- Detect AI-generated and manipulated audio.
- Extract meaningful features from audio recordings.
- Classify audio using a Machine Learning model.
- Provide a simple web interface for audio analysis.
- Display prediction results to users.

## ✨ Key Features

- **User Authentication:** User registration and login.
- **Audio Upload:** Upload audio files for analysis.
- **Deepfake Detection:** Predict whether uploaded audio is Real or Fake.
- **Machine Learning:** Uses a trained Random Forest classifier.
- **Audio Feature Extraction:** Uses MFCC and spectrogram-based features.
- **Dashboard:** Provides an interface to access the application.
- **Prediction Results:** Displays the classification result.
- **Web-Based Application:** Accessible through a browser.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript, Bootstrap |
| Machine Learning | Scikit-learn |
| Audio Processing | Librosa, SoundFile |
| Numerical Processing | NumPy |
| Model Storage | Joblib |
| Authentication | Flask-Login |
| Deployment | Render |
| Version Control | Git and GitHub |

## 🤖 Machine Learning Approach

The project uses a Random Forest classifier for audio classification.

**Audio processing workflow:**

1. User uploads an audio file.
2. The application loads and processes the audio.
3. Audio features are extracted using MFCC and spectrogram-based techniques.
4. Extracted features are passed to the trained Random Forest model.
5. The model predicts whether the audio is Real or Fake.
6. The prediction result is displayed on the website.

## 📊 Model Performance

| Parameter | Details |
|---|---|
| Algorithm | Random Forest |
| Feature Extraction | MFCC and spectrogram-based features |
| Classification | Real / Fake |
| Reported Accuracy | 92% |

*Note: The 92% accuracy is the reported result from this project's model evaluation.*

## 💻 Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Harshakb48/deepfake-audio-detection.git
```

### 2. Navigate to the Project Folder

```bash
cd deepfake-audio-detection
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use:

```powershell
venv\Scripts\activate.bat
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python scripts/run.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000
```

## 🌐 Live Deployment

The application is deployed using Render.

🚀 **Live Application:**  
https://deepfake-audio-detection-nc6s.onrender.com/about

**Deployment Information:**
- Hosting Platform: Render
- Application Framework: Flask
- Server: Gunicorn
- Deployment Source: GitHub

*Note: The application uses Render's free hosting plan. It may sleep after inactivity, so the first request can take some time to load.*

## 🔮 Future Enhancements

- Improve model accuracy with additional training data.
- Support more audio formats.
- Add advanced deepfake detection techniques.
- Improve prediction history and reporting.
- Develop real-time audio detection.
- Enhance the user interface.

## 👨‍💻 Developer

**Harshavardhana K B**

- GitHub: [Harshakb48](https://github.com/Harshakb48)
- Project Repository: [Deepfake Audio Detection](https://github.com/Harshakb48/deepfake-audio-detection)

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python, Flask, and Machine Learning.**