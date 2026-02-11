import sounddevice as sd
import soundfile as sf

def record_audio(path, duration=5, samplerate=16000):
    """
    Record audio from the default microphone on Linux.
    Saves to WAV file at the given path.
    """
    try:
        print("Recording...")
        audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype='float32')
        sd.wait()
        sf.write(path, audio, samplerate)
        print("Recording complete.")
    except Exception as e:
        print(f"Audio recording error: {e}")
