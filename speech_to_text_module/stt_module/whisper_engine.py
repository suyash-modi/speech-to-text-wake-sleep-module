import whisper
from pydub import AudioSegment
import io
import os

class WhisperEngine:
    def __init__(self, model_size="base"):
        print(f"[INFO] Loading Whisper model: {model_size}")
        self.model = whisper.load_model(model_size)

    def transcribe_audio(self, audio_bytes):
        try:
            # Convert bytes to proper WAV using pydub
            audio = AudioSegment.from_file(io.BytesIO(audio_bytes), format="wav")

            filename = "temp_audio.wav"
            audio.export(filename, format="wav")  # export proper WAV for Whisper

            # Transcribe using Whisper
            result = self.model.transcribe(filename, fp16=False)

            # Delete temp file
            os.remove(filename)

            return result["text"]

        except Exception as e:
            print("[ERROR] Whisper transcription failed:", e)
            return ""
