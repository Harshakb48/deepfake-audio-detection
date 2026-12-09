from flask import Blueprint, render_template, request, redirect, url_for, current_app, flash, jsonify
from werkzeug.utils import secure_filename
from .utils import get_audio_metadata
from .ml import predict
import os

main_bp = Blueprint('main', __name__)

ALLOWED_EXT = {'.wav', '.mp3', '.flac', '.ogg'}

@main_bp.route('/')
def home():
    return render_template('home.html')

@main_bp.route('/about')
def about():
    return render_template('about.html')

@main_bp.route('/dashboard', methods=['GET','POST'])
def dashboard():
    if request.method == 'POST':
        f = request.files.get('audio_file')
        if not f:
            flash('No file uploaded', 'danger')
            return redirect(url_for('main.dashboard'))
        filename = secure_filename(f.filename)
        ext = os.path.splitext(filename)[1].lower()
        if ext not in ALLOWED_EXT:
            flash('Unsupported file type', 'danger')
            return redirect(url_for('main.dashboard'))
        save_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        f.save(save_path)

        metadata = get_audio_metadata(save_path)
        result = predict(save_path)

        return render_template('dashboard.html', metadata=metadata, result=result, filename=filename)

    return render_template('dashboard.html')
