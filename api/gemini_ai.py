"""Google Gemini AI integration for open-ended queries."""

# pyrefly: ignore [missing-import]
from google import genai

from config import Config
from logger import get_logger

log = get_logger(__name__)


class GeminiAI:
    """Sends open-ended prompts to Google Gemini and returns the response."""

    def __init__(self) -> None:
        self._client: genai.Client | None = None
        if Config.GEMINI_API_KEY:
            try:
                self._client = genai.Client(api_key=Config.GEMINI_API_KEY)
                log.info("Gemini AI client initialised.")
            except Exception as exc:
                log.error("Failed to initialise Gemini client: %s", exc)
        else:
            log.warning("Gemini API key is not configured.")

    def ask(self, prompt: str) -> str:
        """Send a prompt to Gemini and return the text response.

        Args:
            prompt: The user's question or request.

        Returns:
            The model's response text or an error message.
        """
        if self._client is None:
            return "Gemini AI is not configured. Please set the GEMINI_API_KEY."
        try:
            log.info("Sending prompt to Gemini: %s", prompt[:80])
            response = self._client.models.generate_content(
                model="gemini-2.0-flash",
                contents=prompt,
            )
            text = response.text.strip() if response.text else "No response from Gemini."
            log.info("Gemini response received.")
            return text
        except Exception as exc:
            log.error("Gemini API error: %s", exc)
            return f"Gemini AI request failed: {exc}"
