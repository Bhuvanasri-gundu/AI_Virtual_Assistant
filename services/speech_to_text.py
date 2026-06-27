"""Speech-to-text service using SpeechRecognition."""

import speech_recognition as sr

from logger import get_logger

log = get_logger(__name__)


class SpeechToText:
    """Captures microphone input and converts it to text via Google STT."""

    def __init__(self) -> None:
        self._recognizer = sr.Recognizer()
        self._recognizer.pause_threshold = 1.0
        self._recognizer.energy_threshold = 300

    def listen(self, timeout: int = 5, phrase_limit: int = 10) -> str:
        """Listen to the microphone and return recognised text.

        Args:
            timeout: Seconds to wait for speech to begin.
            phrase_limit: Maximum seconds of speech to capture.

        Returns:
            Recognised text in lowercase, or an empty string on failure.
        """
        try:
            with sr.Microphone() as source:
                log.info("Adjusting for ambient noise...")
                self._recognizer.adjust_for_ambient_noise(source, duration=0.5)
                log.info("Listening...")
                audio = self._recognizer.listen(
                    source, timeout=timeout, phrase_time_limit=phrase_limit
                )
            log.info("Recognising speech...")
            text = self._recognizer.recognize_google(audio)
            log.info("Recognised: %s", text)
            return text.lower()
        except sr.WaitTimeoutError:
            log.warning("Listening timed out; no speech detected.")
        except sr.UnknownValueError:
            log.warning("Could not understand the audio.")
        except sr.RequestError as exc:
            log.error("Speech recognition service error: %s", exc)
        except OSError as exc:
            log.error("Microphone not available: %s", exc)
        return ""
