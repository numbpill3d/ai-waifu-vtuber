from faster_whisper import WhisperModel

# Use a small model so it downloads fast
model = WhisperModel("tiny", device="cpu")

def transcribe_audio(path):
    """
    Transcribe audio using faster-whisper.
    Returns a text string.
    """
    try:
        segments, info = model.transcribe(path)
        text = " ".join([seg.text for seg in segments])
        return text.strip()
    except Exception as e:
        print(f"STT error: {e}")
        return ""
