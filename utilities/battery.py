"""Battery monitoring utility."""

import psutil

from logger import get_logger

log = get_logger(__name__)


class BatteryMonitor:
    """Reports battery status using psutil."""

    @staticmethod
    def status() -> str:
        """Return a human-readable battery status string.

        Returns:
            Battery percentage and plugged-in state, or a message if
            no battery is detected.
        """
        battery = psutil.sensors_battery()
        if battery is None:
            log.info("No battery detected (desktop system).")
            return "No battery detected. This appears to be a desktop system."
        plugged = "plugged in" if battery.power_plugged else "not plugged in"
        msg = f"Battery is at {battery.percent:.0f}% and {plugged}."
        log.info(msg)
        return msg
