import tempfile
import os

# Force Python to know FFmpeg path
os.environ["PATH"] += os.pathsep + r"C:\ffmpeg\ffmpeg-8.0-essentials_build\bin"
import whisper

model = whisper.load_model("base")

def transcribe_audio(uploaded_file):
    # Save uploaded file to a temporary location
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
        tmp.write(uploaded_file.read())
        tmp_path = tmp.name

    # Perform transcription
    result = model.transcribe(tmp_path)

    # Clean up temp file
    os.remove(tmp_path)

    return result['text']
