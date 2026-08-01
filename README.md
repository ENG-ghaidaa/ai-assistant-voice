# AI Voice Assistant

A Voice-to-Voice AI Assistant that implements the complete workflow:

Speech-to-Text (STT) → LLM Processing → Text-to-Speech (TTS)

This project receives voice input from the user, converts it into text, sends the text to a Large Language Model using Cohere API to generate a response, then converts the generated response back into speech.

## Features

- Capture audio input from the user's microphone.
- Convert speech into text using SpeechRecognition.
- Process user text using Cohere Large Language Model.
- Convert AI-generated responses into speech using pyttsx3.
- Save generated voice responses as MP3 files using gTTS.
- Secure API key management using environment variables.

## Project Workflow

### 1. Speech-to-Text (STT)

The assistant receives voice input through the microphone.

The SpeechRecognition library processes the audio and converts the user's speech into written text using Google Web Speech API.

Example:

User voice:
"How does artificial intelligence work?"

Converted text:

"How does artificial intelligence work?"

---

### 2. LLM Processing

The converted text is sent to the Cohere Large Language Model API.

Cohere analyzes the user's request and generates a suitable response.

Example:

Input:

"What is machine learning?"

Output:

"Machine learning is a branch of artificial intelligence that allows computers to learn from data."

---

### 3. Text-to-Speech (TTS)

The generated response from Cohere is converted into audio.

The project uses:

- pyttsx3 for voice playback.
- gTTS for generating MP3 audio files.

The user can listen to the assistant response through the computer speakers.

---

# Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Main programming language |
| SpeechRecognition | Speech-to-Text conversion |
| Cohere API | Large Language Model processing |
| pyttsx3 | Text-to-Speech playback |
| gTTS | Save speech as MP3 |
| python-dotenv | Manage environment variables |

---

# Requirements

Before running the project, make sure you have:

- Python 3.8 or higher
- Working microphone
- Internet connection
- Cohere API Key

---

# Installation

## 1. Clone Repository

```bash
git clone https://github.com/ENG-ghaidaa/ai-assistant-voice.git
