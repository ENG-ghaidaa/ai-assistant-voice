# AI Assistant Voice

A simple AI voice assistant that demonstrates the full flow: Speech-to-Text (STT) → LLM processing → Text-to-Speech (TTS).

Features
- Capture microphone audio and transcribe to text (SpeechRecognition + Google Web Speech API by default)
- Send transcribed text to a Large Language Model (OpenAI used by default) to generate a reply
- Convert the reply into audible speech (pyttsx3 for local playback) and optionally save to MP3 via gTTS

Requirements
- Python 3.8+
- A working microphone
- (Optional) An OpenAI API key if you want to use OpenAI as the LLM

Quickstart
1. Create and activate a virtual environment:
   python -m venv venv
   source venv/bin/activate  # macOS / Linux
   venv\Scripts\activate     # Windows

2. Install dependencies:
   pip install -r requirements.txt

3. Create a .env file from .env.example and add your OPENAI_API_KEY if you want LLM integration.

4. Run:
   python main.py

Notes
- The default STT (SpeechRecognition using Google Web Speech) requires internet. You can swap transcribe_audio() to use Whisper, VOSK, or another STT engine.
- pyttsx3 provides offline TTS playback. gTTS is used to save MP3 files (requires internet).

Security and privacy
- Keep your API keys secret. Do not commit real keys to the repository. Use the .env file or environment variables.

License
This project is provided under the MIT License. See LICENSE for details.
