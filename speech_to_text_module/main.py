from stt_module.whisper_engine import WhisperEngine
from stt_module.toggler import WakeSleepToggler
from stt_module.recognizer import Recognizer

toggler = WakeSleepToggler()
whisper_engine = WhisperEngine()
recognizer = Recognizer()

print("=== Real-Time Speech-to-Text Module ===")
print("Say 'Hi' to start transcription and 'Bye' to stop.")
print("-----------------------------------------")

while True:
    # Wait for wake word
    while not toggler.is_listening:
        audio_bytes = recognizer.capture_audio(short=True)
        text = recognizer.quick_recognize(audio_bytes)
        # Debug: Show what we heard
        if text.strip():
            print(f"🔍 Heard: '{text}'")
        # Only show feedback when wake word is detected
        if text.strip() and "hi" in text.lower():
            print(f"✅ Wake word 'hi' found in: '{text}'")
        toggler.update_state(text)

    # Transcription mode active
    print("🎤 Transcription ON - Speak now (Say 'Bye' to stop)")
    
    long_audio_bytes = recognizer.capture_audio(short=False)
    
    
    quick_text = recognizer.quick_recognize(long_audio_bytes)
    
    if quick_text.strip():
        # Only run expensive Whisper if there's actual speech content
        try:
            transcription = whisper_engine.transcribe_audio(long_audio_bytes)
            if transcription.strip():
                print("📝 Transcription:", transcription)
                toggler.update_state(transcription)
        except Exception as e:
            print("[ERROR] Whisper transcription failed:", e)
    else:
        print("🔇 No speech detected, skipping Whisper transcription")
