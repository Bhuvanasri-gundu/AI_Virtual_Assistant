"""Memory monitoring utility."""

import psutil

from logger import get_logger

log = get_logger(__name__)


class MemoryMonitor:
    """Reports RAM usage statistics."""

    @staticmethod
    def usage() -> str:
        """Return current memory usage as a formatted string.

        Returns:
            A string with total, used, available RAM, and usage percentage.
        """
        mem = psutil.virtual_memory()
        total_gb = mem.total / (1024 ** 3)
        used_gb = mem.used / (1024 ** 3)
        available_gb = mem.available / (1024 ** 3)
        msg = (
            f"RAM usage: {mem.percent}%. "
            f"Total: {total_gb:.1f} GB, Used: {used_gb:.1f} GB, "
            f"Available: {available_gb:.1f} GB."
        )
        log.info(msg)
        return msg
