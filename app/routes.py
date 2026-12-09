import os
import uuid

from flask import Blueprint, render_template, request, redirect, url_for, current_app, flash
from werkzeug.utils import secure_filename

from .ml import predict
from .utils import get_audio_metadata

main_bp = Blueprint('main', __name__)

ALLOWED_EXT = {'.wav', '.mp3', '.flac', '.ogg'}


def _remove(path):
    try:
        os.remove(path)
    except OSError:
        pass


@main_bp.route('/')
def home():
    return render_template('home.html')


@main_bp.route('/about')
def about():
    return render_template('about.html')


@main_bp.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if request.method == 'POST':
        f = request.files.get('audio_file')
        if not f or not f.filename:
            flash('No file uploaded', 'danger')
            return redirect(url_for('main.dashboard'))

        original = secure_filename(f.filename)
        ext = os.path.splitext(original)[1].lower()
        if ext not in ALLOWED_EXT:
            flash('Unsupported file type. Use WAV, MP3, FLAC or OGG.', 'danger')
            return redirect(url_for('main.dashboard'))

        # unique stored name so uploads never overwrite each other
        filename = f"{uuid.uuid4().hex[:8]}_{original}"
        save_path = os.path.join(current_app.config['UPLOAD_FOLDER'], filename)
        f.save(save_path)

        try:
            metadata = get_audio_metadata(save_path, display_name=original)
            result = predict(save_path)
        except FileNotFoundError as e:
            _remove(save_path)
            flash(str(e), 'warning')
            return redirect(url_for('main.dashboard'))
        except Exception as e:
            _remove(save_path)
            current_app.logger.exception("Analysis failed")
            flash('Could not analyze this audio file. It may be corrupt or in an unsupported format.', 'danger')
            return redirect(url_for('main.dashboard'))

        return render_template('dashboard.html', metadata=metadata, result=result, filename=filename)

    return render_template('dashboard.html')
