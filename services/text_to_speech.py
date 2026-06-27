"""Text-to-speech service using pyttsx3."""

import pyttsx3

from config import Config
from logger import get_logger

log = get_logger(__name__)


class TextToSpeech:
    """Converts text to audible speech via the system TTS engine."""

    def __init__(self) -> None:
        try:
            self._engine = pyttsx3.init()
            self._engine.setProperty("rate", Config.SPEECH_RATE)
            self._engine.setProperty("volume", Config.SPEECH_VOLUME)
            voices = self._engine.getProperty("voices")
            if len(voices) > 1:
                self._engine.setProperty("voice", voices[1].id)
            log.info("TTS engine initialised.")
        except Exception as exc:
            log.error("Failed to initialise TTS engine: %s", exc)
            self._engine = None

    def speak(self, text: str) -> None:
        """Speak the given text aloud and log it.

        Args:
            text: The string to be spoken.
        """
        if not text:
            return
        log.info("Speaking: %s", text)
        print(f"Assistant: {text}")
        if self._engine is None:
            log.warning("TTS engine unavailable; output is text-only.")
            return
        try:
            self._engine.say(text)
            self._engine.runAndWait()
        except Exception as exc:
            log.error("TTS error: %s", exc)
