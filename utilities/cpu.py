"""CPU monitoring utility."""

import psutil

from logger import get_logger

log = get_logger(__name__)


class CpuMonitor:
    """Reports CPU usage statistics."""

    @staticmethod
    def usage() -> str:
        """Return current CPU usage as a formatted string.

        Returns:
            A string describing per-core and overall CPU utilisation.
        """
        overall = psutil.cpu_percent(interval=1)
        cores = psutil.cpu_percent(interval=0, percpu=True)
        core_details = ", ".join(f"Core {i}: {p}%" for i, p in enumerate(cores))
        msg = f"Overall CPU usage: {overall}%. Per-core: {core_details}."
        log.info(msg)
        return msg
