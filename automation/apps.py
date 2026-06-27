"""Application launcher for common desktop programs."""

import os
import subprocess

from logger import get_logger

log = get_logger(__name__)

APP_REGISTRY: dict[str, list[str]] = {
    "notepad": ["notepad.exe"],
    "calculator": ["calc.exe"],
    "paint": ["mspaint.exe"],
    "camera": ["microsoft.windows.camera:"],
    "file explorer": ["explorer.exe"],
    "downloads": ["explorer.exe", os.path.expanduser("~\\Downloads")],
    "task manager": ["taskmgr.exe"],
    "command prompt": ["cmd.exe"],
    "powershell": ["powershell.exe"],
    "control panel": ["control.exe"],
    "settings": ["ms-settings:"],
    "snipping tool": ["snippingtool.exe"],
    "wordpad": ["write.exe"],
    "chrome": [
        os.path.expandvars(
            r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"
        )
    ],
    "google chrome": [
        os.path.expandvars(
            r"%ProgramFiles%\Google\Chrome\Application\chrome.exe"
        )
    ],
    "edge": ["msedge.exe"],
    "microsoft edge": ["msedge.exe"],
    "vscode": ["code"],
    "visual studio code": ["code"],
    "vs code": ["code"],
}

_URI_PREFIXES = ("ms-", "microsoft.")


class AppLauncher:
    """Opens installed desktop applications by name."""

    @staticmethod
    def open(app_name: str) -> str:
        """Launch an application by its common name.

        Args:
            app_name: Human-readable application name (case-insensitive).

        Returns:
            Confirmation or error message.
        """
        key = app_name.strip().lower()

        if key in APP_REGISTRY:
            cmd = APP_REGISTRY[key]
            try:
                if any(cmd[0].startswith(p) for p in _URI_PREFIXES):
                    os.startfile(cmd[0])
                else:
                    subprocess.Popen(cmd, shell=False)
                msg = f"Opening {app_name}."
                log.info(msg)
                return msg
            except FileNotFoundError:
                msg = f"Application '{app_name}' not found on this system."
                log.warning(msg)
                return msg
            except Exception as exc:
                log.error("Failed to open %s: %s", app_name, exc)
                return f"Could not open {app_name}: {exc}"

        try:
            os.startfile(key)
            msg = f"Attempting to open '{app_name}' via system association."
            log.info(msg)
            return msg
        except OSError:
            msg = f"Application '{app_name}' is not recognised. Please check the name."
            log.warning(msg)
            return msg
