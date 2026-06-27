"""System-level automation: volume, music, shutdown/restart/sleep/lock."""

import ctypes
import os
import random
import subprocess
from pathlib import Path

import pyautogui

from config import Config
from logger import get_logger

log = get_logger(__name__)


class SystemAutomation:
    """Controls system-level operations like volume and local media playback."""

    @staticmethod
    def volume_up(steps: int = 5) -> str:
        """Increase system volume.

        Args:
            steps: Number of volume-up key presses.

        Returns:
            Confirmation message.
        """
        for _ in range(steps):
            pyautogui.press("volumeup")
        msg = f"Volume increased by {steps} steps."
        log.info(msg)
        return msg

    @staticmethod
    def volume_down(steps: int = 5) -> str:
        """Decrease system volume.

        Args:
            steps: Number of volume-down key presses.

        Returns:
            Confirmation message.
        """
        for _ in range(steps):
            pyautogui.press("volumedown")
        msg = f"Volume decreased by {steps} steps."
        log.info(msg)
        return msg

    @staticmethod
    def mute() -> str:
        """Toggle system mute."""
        pyautogui.press("volumemute")
        msg = "Volume mute toggled."
        log.info(msg)
        return msg

    @staticmethod
    def play_music() -> str:
        """Play a random audio file from the configured music directory.

        Returns:
            Confirmation or error message.
        """
        music_dir = Config.MUSIC_DIR
        if not music_dir or not Path(music_dir).is_dir():
            msg = "Music directory is not configured or does not exist."
            log.warning(msg)
            return msg

        extensions = {".mp3", ".wav", ".flac", ".aac", ".wma", ".ogg"}
        songs = [
            f for f in Path(music_dir).iterdir()
            if f.suffix.lower() in extensions
        ]
        if not songs:
            msg = "No audio files found in the music directory."
            log.warning(msg)
            return msg

        song = random.choice(songs)
        try:
            os.startfile(str(song))
            msg = f"Now playing: {song.name}"
            log.info(msg)
            return msg
        except Exception as exc:
            log.error("Failed to play music: %s", exc)
            return f"Could not play music: {exc}"

    @staticmethod
    def shutdown() -> str:
        """Shut down the computer."""
        log.info("System shutdown initiated.")
        subprocess.Popen(["shutdown", "/s", "/t", "5"], shell=False)
        return "Shutting down in 5 seconds."

    @staticmethod
    def restart() -> str:
        """Restart the computer."""
        log.info("System restart initiated.")
        subprocess.Popen(["shutdown", "/r", "/t", "5"], shell=False)
        return "Restarting in 5 seconds."

    @staticmethod
    def sleep() -> str:
        """Put the computer to sleep."""
        log.info("System sleep initiated.")
        try:
            subprocess.Popen(
                ["rundll32.exe", "powrprof.dll,SetSuspendState", "0", "1", "0"],
                shell=False,
            )
            return "Putting the system to sleep."
        except Exception as exc:
            log.error("Sleep failed: %s", exc)
            return f"Could not put system to sleep: {exc}"

    @staticmethod
    def lock() -> str:
        """Lock the workstation."""
        log.info("Locking workstation.")
        try:
            ctypes.windll.user32.LockWorkStation()
            return "Workstation locked."
        except Exception as exc:
            log.error("Lock failed: %s", exc)
            return f"Could not lock the workstation: {exc}"
