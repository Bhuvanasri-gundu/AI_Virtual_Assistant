"""Core assistant orchestrating the listen-route-respond loop."""

from command_router import CommandRouter
from config import Config
from conversation import Conversation
from logger import get_logger
from speech import Speech

log = get_logger(__name__)

EXIT_COMMANDS = {"exit", "quit", "stop", "goodbye", "bye", "shut up"}


class Assistant:
    """Voice-driven virtual assistant.

    Lifecycle:
        1. Greet the user.
        2. Listen for a voice command.
        3. Check conversation match.
        4. Route the command to the appropriate handler if not conversational.
        5. Speak the response.
        6. Repeat until an exit command or farewell is received.
    """

    def __init__(self) -> None:
        Config.ensure_dirs()
        self._speech = Speech()
        self._router = CommandRouter()
        log.info("Assistant initialised.")

    def greet(self) -> None:
        """Deliver an opening greeting based on the time of day."""
        from datetime import datetime

        hour = datetime.now().hour
        if hour < 12:
            greeting = "Good morning"
        elif hour < 17:
            greeting = "Good afternoon"
        else:
            greeting = "Good evening"
        self._speech.speak(f"{greeting}. I am your virtual assistant. How can I help you?")

    def run(self) -> None:
        """Start the main listen-route-respond loop."""
        self.greet()
        while True:
            command = self._speech.listen()
            if not command:
                continue
            if command in EXIT_COMMANDS:
                self._speech.speak("Goodbye. Have a great day.")
                log.info("Exit command received. Shutting down.")
                break

            # 1. Try conversational response first
            conv_res = Conversation.match(command)
            if conv_res is not None:
                self._speech.speak(conv_res.response)
                if conv_res.is_farewell:
                    log.info("Conversational farewell received. Shutting down.")
                    break
                continue

            # 2. Try rule-based commands and fallback to Gemini
            response = self._router.route(command)
            self._speech.speak(response)
