"""Command router mapping voice commands to handler functions."""

import re
from datetime import datetime

import pyjokes

from api.gemini_ai import GeminiAI
from api.news import NewsService
from api.weather import WeatherService
from automation.apps import AppLauncher
from automation.browser import BrowserAutomation
from automation.system import SystemAutomation
from logger import get_logger
from services.wikipedia_service import WikipediaService
from utilities.battery import BatteryMonitor
from utilities.cpu import CpuMonitor
from utilities.memory import MemoryMonitor
from utilities.screenshot import ScreenshotUtil

log = get_logger(__name__)


def _normalize(text: str) -> str:
    """Lowercase, collapse whitespace, strip punctuation."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s]", "", text)
    return re.sub(r"\s+", " ", text).strip()


class CommandRouter:
    """Maps spoken commands to executable handlers using intent-based matching.

    Evaluation order:
        1. Greeting
        2. System power / lock / sleep
        3. Volume / mute
        4. Screenshot
        5. Utilities (battery, cpu, memory, time, date, joke)
        6. Search commands (wikipedia, google search)
        7. YouTube play
        8. Weather / news
        9. Browser sites (open youtube/google/github/gmail/URL)
       10. Application launch
       11. Local music
       12. Gemini AI fallback
    """

    def __init__(self) -> None:
        self._gemini = GeminiAI()
        self._routes: list[tuple[re.Pattern, str]] = [
            # System power
            (re.compile(r"\b(shut\s*down)\b"), "shutdown"),
            (re.compile(r"\brestart\b"), "restart"),
            (re.compile(r"\bsleep\b"), "sleep"),
            (re.compile(r"\block\b"), "lock"),

            # Volume
            (re.compile(r"\bvolume\s*up\b"), "vol_up"),
            (re.compile(r"\bvolume\s*down\b"), "vol_down"),
            (re.compile(r"\b(mute|unmute)\b"), "mute"),

            # Screenshot
            (re.compile(r"\bscreenshot\b"), "screenshot"),

            # Utilities
            (re.compile(r"\bbattery\b"), "battery"),
            (re.compile(r"\bcpu\b"), "cpu"),
            (re.compile(r"\b(ram|memory)\b"), "memory"),
            (re.compile(r"\btime\b"), "time"),
            (re.compile(r"\bdate\b"), "date"),
            (re.compile(r"\bjoke\b"), "joke"),

            # Search: wikipedia
            (re.compile(r"\b(search\s+wikipedia|wikipedia)\s+(.+)"), "wikipedia"),

            # Search: google
            (re.compile(r"\bsearch\s+google\s+(.+)"), "google_search"),

            # YouTube play
            (re.compile(r"\bplay\s+(.+?)\s+on\s+youtube\b"), "youtube_play"),
            (re.compile(r"\bplay\s+(.+?)\s+youtube\b"), "youtube_play"),

            # Weather
            (re.compile(r"\bweather\b(.*)"), "weather"),

            # News
            (re.compile(r"\b(news|headlines)\b"), "news"),

            # Browser sites (before generic "open" app)
            (re.compile(r"\bopen\s+youtube\b"), "open_youtube"),
            (re.compile(r"\bopen\s+google\b"), "open_google"),
            (re.compile(r"\bopen\s+github\b"), "open_github"),
            (re.compile(r"\bopen\s+gmail\b"), "open_gmail"),
            (re.compile(
                r"\bopen\s+(https?://\S+|www\.\S+|\S+\.com|\S+\.org|\S+\.net|\S+\.io|\S+\.dev)\b"
            ), "open_url"),

            # Application launch
            (re.compile(r"\bopen\s+(.+)"), "open_app"),

            # Local music (after "play ... on youtube" so it does not steal)
            (re.compile(r"\b(play\s+music|play\s+song|play\s+songs)\b"), "play_music"),
        ]

        self._handlers: dict[str, callable] = {
            "shutdown": self._shutdown,
            "restart": self._restart,
            "sleep": self._sleep,
            "lock": self._lock,
            "vol_up": self._vol_up,
            "vol_down": self._vol_down,
            "mute": self._mute,
            "screenshot": self._screenshot,
            "battery": self._battery,
            "cpu": self._cpu,
            "memory": self._memory,
            "time": self._time,
            "date": self._date,
            "joke": self._joke,
            "wikipedia": self._wikipedia,
            "google_search": self._google_search,
            "youtube_play": self._youtube_play,
            "weather": self._weather,
            "news": self._news,
            "open_youtube": self._open_youtube,
            "open_google": self._open_google,
            "open_github": self._open_github,
            "open_gmail": self._open_gmail,
            "open_url": self._open_url,
            "open_app": self._open_app,
            "play_music": self._play_music,
        }

    def route(self, command: str) -> str:
        """Route a command to the appropriate handler.

        Args:
            command: The user's spoken command (raw).

        Returns:
            The response string from the matched handler or Gemini AI.
        """
        if not command:
            return "I did not catch that. Could you repeat?"

        normalized = _normalize(command)
        log.info("Routing command: %s", normalized)

        for pattern, intent in self._routes:
            match = pattern.search(normalized)
            if match:
                log.info("Matched intent: %s", intent)
                handler = self._handlers[intent]
                return handler(normalized, match)

        log.info("No rule matched; forwarding to Gemini AI.")
        return self._gemini.ask(command)

    # -- Handlers --

    @staticmethod
    def _time(_cmd: str, _m: re.Match) -> str:
        return f"The current time is {datetime.now().strftime('%I:%M %p')}."

    @staticmethod
    def _date(_cmd: str, _m: re.Match) -> str:
        return f"Today is {datetime.now().strftime('%A, %B %d, %Y')}."

    @staticmethod
    def _joke(_cmd: str, _m: re.Match) -> str:
        return pyjokes.get_joke()

    @staticmethod
    def _battery(_cmd: str, _m: re.Match) -> str:
        return BatteryMonitor.status()

    @staticmethod
    def _cpu(_cmd: str, _m: re.Match) -> str:
        return CpuMonitor.usage()

    @staticmethod
    def _memory(_cmd: str, _m: re.Match) -> str:
        return MemoryMonitor.usage()

    @staticmethod
    def _screenshot(_cmd: str, _m: re.Match) -> str:
        return ScreenshotUtil.capture()

    @staticmethod
    def _vol_up(_cmd: str, _m: re.Match) -> str:
        return SystemAutomation.volume_up()

    @staticmethod
    def _vol_down(_cmd: str, _m: re.Match) -> str:
        return SystemAutomation.volume_down()

    @staticmethod
    def _mute(_cmd: str, _m: re.Match) -> str:
        return SystemAutomation.mute()

    @staticmethod
    def _shutdown(_cmd: str, _m: re.Match) -> str:
        return SystemAutomation.shutdown()

    @staticmethod
    def _restart(_cmd: str, _m: re.Match) -> str:
        return SystemAutomation.restart()

    @staticmethod
    def _sleep(_cmd: str, _m: re.Match) -> str:
        return SystemAutomation.sleep()

    @staticmethod
    def _lock(_cmd: str, _m: re.Match) -> str:
        return SystemAutomation.lock()

    @staticmethod
    def _weather(_cmd: str, m: re.Match) -> str:
        remainder = m.group(1).strip() if m.lastindex and m.group(1) else ""
        city = re.sub(r"^(in|for|of|at)\s+", "", remainder).strip() or None
        return WeatherService.get(city)

    @staticmethod
    def _news(_cmd: str, _m: re.Match) -> str:
        return NewsService.headlines()

    @staticmethod
    def _wikipedia(_cmd: str, m: re.Match) -> str:
        query = m.group(2).strip() if m.lastindex and m.lastindex >= 2 else ""
        query = re.sub(r"^(search|for|about)\s+", "", query).strip()
        if not query:
            return "What would you like me to look up on Wikipedia?"
        return WikipediaService.search(query)

    @staticmethod
    def _google_search(_cmd: str, m: re.Match) -> str:
        query = m.group(1).strip()
        if not query:
            return "What would you like me to search on Google?"
        return BrowserAutomation.google_search(query)

    @staticmethod
    def _youtube_play(_cmd: str, m: re.Match) -> str:
        query = m.group(1).strip()
        if not query:
            return "What would you like me to play on YouTube?"
        return BrowserAutomation.youtube_search(query)

    @staticmethod
    def _open_youtube(_cmd: str, _m: re.Match) -> str:
        return BrowserAutomation.open_website("https://www.youtube.com")

    @staticmethod
    def _open_google(_cmd: str, _m: re.Match) -> str:
        return BrowserAutomation.open_website("https://www.google.com")

    @staticmethod
    def _open_github(_cmd: str, _m: re.Match) -> str:
        return BrowserAutomation.open_website("https://www.github.com")

    @staticmethod
    def _open_gmail(_cmd: str, _m: re.Match) -> str:
        return BrowserAutomation.open_website("https://mail.google.com")

    @staticmethod
    def _open_url(_cmd: str, m: re.Match) -> str:
        url = m.group(1).strip()
        return BrowserAutomation.open_website(url)

    @staticmethod
    def _open_app(_cmd: str, m: re.Match) -> str:
        app = m.group(1).strip()
        return AppLauncher.open(app)

    @staticmethod
    def _play_music(_cmd: str, _m: re.Match) -> str:
        return SystemAutomation.play_music()
