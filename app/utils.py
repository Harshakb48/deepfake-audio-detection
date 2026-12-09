import os

import librosa
import soundfile as sf


def get_audio_metadata(file_path, display_name=None):
    name = display_name or os.path.basename(file_path)
    try:
        info = sf.info(file_path)
        samplerate, channels, fmt = info.samplerate, info.channels, info.format
        duration = info.frames / info.samplerate if info.samplerate else 0
    except Exception:
        # older libsndfile can't read some formats (e.g. mp3); fall back to librosa
        duration = librosa.get_duration(path=file_path)
        samplerate = int(librosa.get_samplerate(file_path))
        channels = '?'
        fmt = os.path.splitext(file_path)[1].lstrip('.').upper()
    return {
        'name': name,
        'format': fmt,
        'samplerate': samplerate,
        'channels': channels,
        'duration': round(duration, 3),
    }
