"""Speech facade combining STT and TTS services."""

from services.speech_to_text import SpeechToText
from services.text_to_speech import TextToSpeech


class Speech:
    """Unified interface for speech input and output."""

    def __init__(self) -> None:
        self.stt = SpeechToText()
        self.tts = TextToSpeech()

    def listen(self, timeout: int = 5, phrase_limit: int = 10) -> str:
        """Listen for voice input and return text.

        Args:
            timeout: Seconds to wait for speech to begin.
            phrase_limit: Maximum seconds of speech to capture.

        Returns:
            Recognised text in lowercase, or empty string.
        """
        return self.stt.listen(timeout=timeout, phrase_limit=phrase_limit)

    def speak(self, text: str) -> None:
        """Speak text aloud.

        Args:
            text: The string to be spoken.
        """
        self.tts.speak(text)
