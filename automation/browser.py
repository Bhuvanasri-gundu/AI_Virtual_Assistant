"""Browser automation: open URLs, Google/YouTube search."""

import webbrowser

import pywhatkit

from logger import get_logger

log = get_logger(__name__)


class BrowserAutomation:
    """Handles web browsing, Google search, and YouTube playback."""

    @staticmethod
    def open_website(url: str) -> str:
        """Open a URL in the default browser.

        Args:
            url: The web address to open.

        Returns:
            Confirmation message.
        """
        if not url.startswith(("http://", "https://")):
            url = f"https://{url}"
        try:
            webbrowser.open(url)
            msg = f"Opening {url} in the browser."
            log.info(msg)
            return msg
        except Exception as exc:
            log.error("Failed to open URL %s: %s", url, exc)
            return f"Could not open {url}: {exc}"

    @staticmethod
    def google_search(query: str) -> str:
        """Perform a Google search in the default browser.

        Args:
            query: Search terms.

        Returns:
            Confirmation message.
        """
        try:
            pywhatkit.search(query)
            msg = f"Searching Google for '{query}'."
            log.info(msg)
            return msg
        except Exception as exc:
            log.error("Google search failed: %s", exc)
            return f"Google search failed: {exc}"

    @staticmethod
    def youtube_search(query: str) -> str:
        """Play the first YouTube result for the query.

        Args:
            query: Video search terms.

        Returns:
            Confirmation message.
        """
        try:
            pywhatkit.playonyt(query)
            msg = f"Playing '{query}' on YouTube."
            log.info(msg)
            return msg
        except Exception as exc:
            log.error("YouTube search failed: %s", exc)
            return f"YouTube search failed: {exc}"
