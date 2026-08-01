"""
AI Voice Assistant

Workflow:
1. Speech-to-Text:
   Capture user's voice and convert it into text.

2. LLM Processing:
   Send text to Cohere AI and generate a response.

3. Text-to-Speech:
   Convert AI response into voice.

"""

import os
import time
import logging

from dotenv import load_dotenv

import speech_recognition as sr
import cohere
import pyttsx3
from gtts import gTTS


# Load environment variables
load_dotenv()


# Logging setup
logging.basicConfig(level=logging.INFO)

logger = logging.getLogger("AI-Voice-Assistant")


# -----------------------------
# Initialize Text To Speech
# -----------------------------

engine = pyttsx3.init()

engine.setProperty(
    "rate",
    150
)


# -----------------------------
# Initialize Cohere
# -----------------------------

COHERE_API_KEY = os.getenv("COHERE_API_KEY")


if not COHERE_API_KEY:
    raise ValueError(
        "COHERE_API_KEY is missing. Add it to .env file"
    )


co = cohere.Client(
    COHERE_API_KEY
)


# -----------------------------
# Speech To Text
# -----------------------------

def speech_to_text():

    recognizer = sr.Recognizer()


    with sr.Microphone() as source:

        print("\nListening...")

        recognizer.adjust_for_ambient_noise(
            source,
            duration=1
        )


        try:

            audio = recognizer.listen(
                source,
                timeout=6,
                phrase_time_limit=10
            )


        except sr.WaitTimeoutError:

            return ""


    try:

        text = recognizer.recognize_google(
            audio,
            language="en-US"
        )


        print(
            "You:",
            text
        )


        return text



    except sr.UnknownValueError:

        print(
            "Could not understand audio"
        )

        return ""



    except sr.RequestError:

        print(
            "Speech recognition service unavailable"
        )

        return ""



# -----------------------------
# Cohere LLM
# -----------------------------

def generate_response(text):

    print(
        "\nProcessing with Cohere..."
    )


    try:

        response = co.chat(

            model="command-a-03-2025",

            message=text

        )


        answer = response.text


        print(
            "Assistant:",
            answer
        )


        return answer



    except Exception as e:


        logger.error(e)


        return (
            "Sorry, I cannot answer right now."
        )



# -----------------------------
# Text To Speech
# -----------------------------

def speak(text):


    print(
        "Speaking..."
    )


    engine.say(
        text
    )

    engine.runAndWait()



# Save response as MP3

def save_audio(text):

    filename = (
        "assistant_response_"
        + str(int(time.time()))
        + ".mp3"
    )


    audio = gTTS(

        text=text,

        lang="en"

    )


    audio.save(
        filename
    )


    print(
        "Audio saved:",
        filename
    )



# -----------------------------
# Exit commands
# -----------------------------

def should_exit(text):

    words = [

        "exit",

        "quit",

        "stop",

        "bye"

    ]


    return any(

        word in text.lower()

        for word in words

    )



# -----------------------------
# Main Program
# -----------------------------

def main():


    print(
        "AI Voice Assistant Started"
    )


    speak(
        "Hello, how can I help you?"
    )



    while True:


        user_text = speech_to_text()



        if not user_text:

            continue



        if should_exit(user_text):


            speak(
                "Goodbye"
            )

            break



        answer = generate_response(
            user_text
        )



        speak(
            answer
        )



        save_audio(
            answer
        )




if __name__ == "__main__":


    try:

        main()


    except KeyboardInterrupt:


        print(
            "\nAssistant stopped"
        )
