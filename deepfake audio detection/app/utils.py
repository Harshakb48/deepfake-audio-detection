import soundfile as sf
import os

def get_audio_metadata(file_path):
    info = sf.info(file_path)
    duration = info.frames / info.samplerate if info.samplerate else 0
    return {
        'name': os.path.basename(file_path),
        'format': info.format,
        'samplerate': info.samplerate,
        'channels': info.channels,
        'duration': round(duration, 3)
    }
