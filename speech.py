"""Text-to-speech using gTTS (Google Text-to-Speech)."""
import os
import subprocess
import sys
import tempfile

from gtts import gTTS
from gtts.lang import tts_langs


def speech_supported(lang_code: str) -> bool:
    return lang_code in tts_langs()


def speak(text: str, lang_code: str) -> None:
    """Synthesize `text` to an mp3 and open it with the system's default player."""
    if not text.strip():
        raise ValueError("Nothing to speak.")
    if not speech_supported(lang_code):
        raise RuntimeError(f"Text-to-speech is not available for '{lang_code}'.")
    path = os.path.join(tempfile.gettempdir(), "codealpha_tts.mp3")
    gTTS(text=text, lang=lang_code).save(path)
    if sys.platform.startswith("win"):
        os.startfile(path)  # noqa: S606
    elif sys.platform == "darwin":
        subprocess.Popen(["open", path])
    else:
        subprocess.Popen(["xdg-open", path])
