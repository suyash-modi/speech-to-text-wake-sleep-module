# 🎤 Wake & Sleep Speech-to-Text Module (Python + Whisper)

## 📌 Overview
This project implements a **real-time speech-to-text (STT)** module that:
- Starts transcribing when a **wake word** (“hi”) is spoken.
- Stops transcribing when a **sleep word** (“bye”) is spoken.
- Uses **OpenAI Whisper** for offline speech recognition.
- Is modular and can later be integrated into mobile apps or backends.

---

## 🧩 Project Structure


speech_to_text_module/
│
├── main.py
├── stt_module/
│ ├── recognizer.py
│ ├── whisper_engine.py
│ ├── toggler.py
│ └── init.py
└── requirements.txt


---

## ⚙️ Setup Instructions

1. Clone the repository:
   ```bash
   git clone https://github.com/suyash-modi/speech-to-text-wake-sleep-module.git
   cd speech_to_text_module
   ```

2. Create a virtual environment (optional but recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # on macOS/Linux
   venv\Scripts\activate     # on Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the module:
   ```bash
   python main.py
   ```

5. Speak into your mic:
   - Say “Hi” → starts transcribing.
   - Say “Bye” → stops transcribing.

### ⚠️ Windows: PyAudio installation
If `pyaudio` fails to install on Windows:
```bash
pip install pipwin
pipwin install pyaudio
```

---



## 🧠 Future Integration (React Native)

This module can later run as a Flask or FastAPI microservice to handle STT requests from a React Native app, or be ported to whisper.cpp for on-device inference.

---

## 👨‍💻 Author

Suyash Modi
GitHub: suyash-modi



