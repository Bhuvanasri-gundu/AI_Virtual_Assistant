"""Conversational response handler for natural phrases.

Checked before the command router. Uses dictionary-based matching
with multiple randomised responses to avoid repetition.
"""

import random
import re
from datetime import datetime

from logger import get_logger

log = get_logger(__name__)


def _normalize(text: str) -> str:
    """Lowercase, collapse whitespace, strip punctuation."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    return re.sub(r"\s+", " ", text).strip()


_GREETING_RESPONSES: list[str] = [
    "Hello there. How can I assist you today?",
    "Hi. What can I do for you?",
    "Hey. I am ready to help.",
    "Hello. What would you like me to do?",
    "Hi there. Go ahead, I am listening.",
]

_GOOD_MORNING_RESPONSES: list[str] = [
    "Good morning. Hope you have a productive day ahead.",
    "Good morning. How can I help you today?",
    "Good morning. What would you like me to do?",
    "Good morning. Ready when you are.",
]

_GOOD_AFTERNOON_RESPONSES: list[str] = [
    "Good afternoon. What can I do for you?",
    "Good afternoon. How may I assist you?",
    "Good afternoon. Let me know how I can help.",
]

_GOOD_EVENING_RESPONSES: list[str] = [
    "Good evening. How can I help you?",
    "Good evening. What would you like me to do?",
    "Good evening. I am here if you need anything.",
]

_THANKS_RESPONSES: list[str] = [
    "You are welcome.",
    "Happy to help.",
    "Glad I could assist.",
    "Anytime. Let me know if you need anything else.",
    "No problem at all.",
]

_HOW_ARE_YOU_RESPONSES: list[str] = [
    "I am doing well, thank you for asking. How can I help?",
    "All systems running smoothly. What can I do for you?",
    "I am functioning perfectly. What do you need?",
    "I am great, thanks. Ready to assist you.",
]

_WHO_ARE_YOU_RESPONSES: list[str] = [
    "I am your AI virtual assistant, here to help you with tasks.",
    "I am a voice-controlled virtual assistant built to make your work easier.",
    "I am your personal AI assistant. Just tell me what you need.",
]

_NAME_RESPONSES: list[str] = [
    "I am your AI Virtual Assistant. I do not have a personal name yet.",
    "You can call me your virtual assistant.",
    "I am just your AI assistant, ready to help.",
]

_CAPABILITIES_RESPONSES: list[str] = [
    "I can search the web, play music, check the weather, read news, "
    "open applications, monitor your system, take screenshots, and much more. "
    "Just ask.",
    "I can help with web searches, YouTube playback, weather updates, "
    "news headlines, app launching, system monitoring, and general questions.",
    "I handle browser tasks, desktop automation, weather, news, Wikipedia lookups, "
    "system utilities, and I can answer open-ended questions using AI.",
]

_HELP_RESPONSES: list[str] = [
    "Of course. Tell me what you need help with.",
    "Absolutely. What would you like me to do?",
    "Sure thing. Go ahead and ask me anything.",
    "I am here to help. What do you need?",
]

_FAREWELL_RESPONSES: list[str] = [
    "Goodbye. Have a great day.",
    "See you later. Take care.",
    "Bye. Feel free to call me anytime.",
    "Goodbye. It was nice talking to you.",
    "Take care. See you next time.",
]

_GOOD_NIGHT_RESPONSES: list[str] = [
    "Good night. Sleep well.",
    "Good night. See you tomorrow.",
    "Good night. Rest well and take care.",
]

# Exact-match phrases mapped to (responses, is_farewell).
_EXACT_MATCHES: dict[str, tuple[list[str], bool]] = {
    "hello": (_GREETING_RESPONSES, False),
    "hi": (_GREETING_RESPONSES, False),
    "hey": (_GREETING_RESPONSES, False),
    "good morning": (_GOOD_MORNING_RESPONSES, False),
    "good afternoon": (_GOOD_AFTERNOON_RESPONSES, False),
    "good evening": (_GOOD_EVENING_RESPONSES, False),
    "thanks": (_THANKS_RESPONSES, False),
    "thank you": (_THANKS_RESPONSES, False),
    "thank you so much": (_THANKS_RESPONSES, False),
    "how are you": (_HOW_ARE_YOU_RESPONSES, False),
    "who are you": (_WHO_ARE_YOU_RESPONSES, False),
    "what is your name": (_NAME_RESPONSES, False),
    "whats your name": (_NAME_RESPONSES, False),
    "what can you do": (_CAPABILITIES_RESPONSES, False),
    "can you help me": (_HELP_RESPONSES, False),
    "help me": (_HELP_RESPONSES, False),
    "help": (_HELP_RESPONSES, False),
    "bye": (_FAREWELL_RESPONSES, True),
    "goodbye": (_FAREWELL_RESPONSES, True),
    "see you": (_FAREWELL_RESPONSES, True),
    "see you later": (_FAREWELL_RESPONSES, True),
    "good night": (_GOOD_NIGHT_RESPONSES, True),
}

# Prefix matches for phrases that may have trailing words.
_PREFIX_MATCHES: list[tuple[str, list[str], bool]] = [
    ("thank you", _THANKS_RESPONSES, False),
    ("thanks", _THANKS_RESPONSES, False),
    ("good morning", _GOOD_MORNING_RESPONSES, False),
    ("good afternoon", _GOOD_AFTERNOON_RESPONSES, False),
    ("good evening", _GOOD_EVENING_RESPONSES, False),
    ("good night", _GOOD_NIGHT_RESPONSES, True),
]


class ConversationResult:
    """Holds the response text and whether the assistant should exit."""

    __slots__ = ("response", "is_farewell")

    def __init__(self, response: str, is_farewell: bool) -> None:
        self.response = response
        self.is_farewell = is_farewell


class Conversation:
    """Handles natural conversational phrases with randomised responses."""

    @staticmethod
    def match(command: str) -> ConversationResult | None:
        """Check if the command is a conversational phrase.

        Args:
            command: Raw user input.

        Returns:
            A ``ConversationResult`` if matched, otherwise ``None``.
        """
        normalized = _normalize(command)
        if not normalized:
            return None

        # Try exact match first.
        entry = _EXACT_MATCHES.get(normalized)
        if entry:
            responses, is_farewell = entry
            reply = random.choice(responses)
            log.info("Conversation exact match: '%s' -> farewell=%s", normalized, is_farewell)
            return ConversationResult(reply, is_farewell)

        # Try prefix match for phrases like "thank you very much".
        for prefix, responses, is_farewell in _PREFIX_MATCHES:
            if normalized.startswith(prefix):
                reply = random.choice(responses)
                log.info("Conversation prefix match: '%s' -> farewell=%s", prefix, is_farewell)
                return ConversationResult(reply, is_farewell)

        return None
