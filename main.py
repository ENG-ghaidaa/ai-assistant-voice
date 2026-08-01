"""
Simple voice assistant example (STT → LLM → TTS).

Steps implemented:
1) Record from microphone and transcribe (SpeechRecognition + Google Web Speech by default)
2) Send text to an LLM (OpenAI by default if OPENAI_API_KEY is set)
3) Speak the LLM reply using pyttsx3 and optionally save an MP3 via gTTS

Notes:
- pyaudio may require system dependencies (portaudio). On Linux use apt/brew on macOS.
- For local STT alternatives, replace transcribe_audio() implementation (Whisper/VOSK).
"""
import os
import time
import logging
from dotenv import load_dotenv

import speech_recognition as sr
import pyttsx3
from gtts import gTTS

# Optional OpenAI LLM
try:
    import openai
except Exception:
    openai = None

load_dotenv()

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("voice-assistant")

engine = pyttsx3.init()
engine.setProperty("rate", 150)

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "OpenAI")

if OPENAI_API_KEY and openai and LLM_PROVIDER.lower() == "openai":
    openai.api_key = OPENAI_API_KEY
    logger.info("OpenAI key loaded — LLM enabled.")
else:
    if not OPENAI_API_KEY:
        logger.info("No OPENAI_API_KEY found — LLM step will echo or use placeholder.")
    else:
        logger.warning("openai package not available — LLM step will be skipped.")


def transcribe_audio(timeout=6, phrase_time_limit=10, language="en-US"):
    """Record from microphone and transcribe using Google Web Speech API via SpeechRecognition."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        logger.info("Adjusting for ambient noise (1s)... please be quiet")
        r.adjust_for_ambient_noise(source, duration=1)
        print("Listening... speak now")
        try:
            audio = r.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
        except sr.WaitTimeoutError:
            logger.info("No speech detected within timeout.")
            return ""

    try:
        text = r.recognize_google(audio, language=language)
        logger.info("Transcribed: %s", text)
        return text
    except sr.UnknownValueError:
        logger.info("Could not understand audio.")
        return ""
    except sr.RequestError as e:
        logger.error("Recognition request failed: %s", e)
        return ""


def llm_process(prompt_text):
    """Send prompt_text to an LLM and return the reply string. Uses OpenAI if configured."""
    if LLM_PROVIDER.lower() == "openai" and OPENAI_API_KEY and openai:
        try:
            resp = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt_text}],
                max_tokens=256,
                temperature=0.6,
            )
            reply = resp["choices"][0]["message"]["content"].strip()
            logger.info("LLM reply: %s", reply)
            return reply
        except Exception as e:
            logger.error("LLM request failed: %s", e)
            return "Sorry, I couldn't generate a reply due to an error."
    else:
        # Fallback behavior if no LLM configured
        logger.info("LLM not configured — using echo fallback.")
        return "I heard: " + prompt_text


def tts_speak(text):
    if not text:
        return
    engine.say(text)
    engine.runAndWait()


def tts_save_mp3(text, filename="response.mp3", lang="en"):
    try:
        tts = gTTS(text=text, lang=lang)
        tts.save(filename)
        logger.info("Saved mp3: %s", filename)
    except Exception as e:
        logger.error("Failed to save mp3 via gTTS: %s", e)


def is_exit_command(text):
    if not text:
        return False
    t = text.strip().lower()
    return any(word in t for word in ["stop", "exit", "quit", "bye", "goodbye"])


def main():
    logger.info("Starting voice assistant. Say 'stop' to exit.")
    time.sleep(0.5)
    greeting = "Hello — how can I help you?"
    print(greeting)
    tts_speak(greeting)

    while True:
        user_text = transcribe_audio(language="en-US")
        if not user_text:
            continue

        if is_exit_command(user_text):
            bye = "Goodbye. Session ended."
            print(bye)
            tts_speak(bye)
            break

        reply = llm_process(user_text)

        print("Assistant:", reply)
        tts_speak(reply)

        timestamp = int(time.time())
        mp3_name = f"response_{timestamp}.mp3"
        tts_save_mp3(reply, filename=mp3_name, lang="en")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        logger.info("Session ended by Ctrl+C")
