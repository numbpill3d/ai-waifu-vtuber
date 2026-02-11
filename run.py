import os
import sys
import json
import time
import subprocess
from utils.promptMaker import *
from utils.translate import *
from utils.TTS import *
from utils.stt import *
from utils.twitch import *
from utils.twitch_config import *
from utils.audio import *
from utils.chat import *

# Removed Windows-only stdout hack
# Removed winsound import

owner_name = "Owner"

def play_audio_linux(path):
    """Play audio using ffplay (Linux-safe)."""
    try:
        subprocess.Popen(
            ["ffplay", "-nodisp", "-autoexit", path],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except Exception as e:
        print(f"Audio playback error: {e}")

def main():
    print("AI VTuber starting on Linux...")

    while True:
        print("Listening...")
        record_audio("input.wav")

        print("Transcribing...")
        text = transcribe_audio("input.wav")
        print(f"You said: {text}")

        if not text:
            continue

        print("Generating prompt...")
        prompt = getPrompt()

        print("Sending to AI...")
        response = chat_with_ai(prompt)
        print(f"AI: {response}")

        print("Generating TTS...")
        tts_path = tts(response)

        print("Playing audio...")
        play_audio_linux(tts_path)

        print("Updating conversation history...")
        update_history(text, response)

        time.sleep(0.5)

if __name__ == "__main__":
    main()
