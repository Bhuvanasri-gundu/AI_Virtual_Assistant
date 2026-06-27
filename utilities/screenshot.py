"""Screenshot utility."""

from datetime import datetime

import pyautogui

from config import Config
from logger import get_logger

log = get_logger(__name__)


class ScreenshotUtil:
    """Captures and saves screenshots."""

    @staticmethod
    def capture() -> str:
        """Take a screenshot and save it to the assets directory.

        Returns:
            A message confirming the save path, or an error description.
        """
        try:
            Config.ensure_dirs()
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            path = Config.ASSETS_DIR / f"screenshot_{timestamp}.png"
            img = pyautogui.screenshot()
            img.save(str(path))
            msg = f"Screenshot saved to {path}."
            log.info(msg)
            return msg
        except Exception as exc:
            log.error("Screenshot failed: %s", exc)
            return f"Failed to take screenshot: {exc}"
