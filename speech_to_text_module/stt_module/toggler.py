class WakeSleepToggler:
    def __init__(self):
        self.is_listening = False

    def update_state(self, text):
        text = text.lower().strip()
        # Wake word
        if "hi" in text:
            if not self.is_listening:
                self.is_listening = True
                print("🟢 Wake word detected — Transcription ON")
        # Sleep word
        elif "bye" in text:
            if self.is_listening:
                self.is_listening = False
                print("🔴 Sleep word detected — Transcription OFF")
