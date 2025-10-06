import speech_recognition as sr
import io
import numpy as np
import wave

class Recognizer:
    def __init__(self):
        self.r = sr.Recognizer()

    def capture_audio(self, short=True):
        """Capture audio from microphone"""
        with sr.Microphone() as source:
            self.r.adjust_for_ambient_noise(source, duration=0.5)
            if short:
                audio = self.r.listen(source, phrase_time_limit=3)
            else:
                audio = self.r.listen(source, phrase_time_limit=8)
        return audio.get_wav_data()

    def quick_recognize(self, audio_bytes):
        """Recognize short audio with Google STT"""
        with sr.AudioFile(io.BytesIO(audio_bytes)) as source:
            audio = self.r.record(source)
            try:
                text = self.r.recognize_google(audio)
                return text
            except sr.UnknownValueError:
                return ""
            except sr.RequestError:
                return ""

    def bytes_to_np(self, audio_bytes):
        """Convert WAV bytes to NumPy float32 array"""
        with io.BytesIO(audio_bytes) as wav_io:
            with wave.open(wav_io, "rb") as wf:
                n_frames = wf.getnframes()
                audio_data = wf.readframes(n_frames)
                samples = np.frombuffer(audio_data, dtype=np.int16).astype(np.float32) / 32768.0
        return samples
