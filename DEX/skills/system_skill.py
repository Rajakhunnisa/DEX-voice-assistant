"""
skills/system_skill.py
Handles system-level commands: volume, brightness, lock screen, shutdown.
"""

import logging
import platform
import subprocess

logger = logging.getLogger("DEX.SystemSkill")

TRIGGERS = [
    "volume", "mute", "unmute", "shutdown", "restart", "lock",
    "louder", "quieter", "increase volume", "decrease volume"
]

class SystemSkill:
    def __init__(self, config):
        self.config = config
        self.os = platform.system().lower()

    def can_handle(self, text: str) -> bool:
        return any(t in text for t in TRIGGERS)

    def execute(self, text: str) -> str:
        if "mute" in text and "un" not in text:
            return self._mute()
        if "unmute" in text:
            return self._unmute()
        if "louder" in text or "increase volume" in text or "volume up" in text:
            return self._volume_up()
        if "quieter" in text or "decrease volume" in text or "volume down" in text:
            return self._volume_down()
        if "lock" in text:
            return self._lock_screen()
        if "shutdown" in text:
            return "Shutdown requires manual confirmation for safety. Please shut down through your OS."
        if "restart" in text:
            return "Restart requires manual confirmation for safety. Please restart through your OS."
        return "I'm not sure what system action you'd like."

    def _mute(self) -> str:
        self._run_cmd(
            windows="nircmd.exe mutesysvolume 1",
            mac="osascript -e 'set volume output muted true'",
            linux="amixer -q -D pulse sset Master mute"
        )
        return "System muted."

    def _unmute(self) -> str:
        self._run_cmd(
            windows="nircmd.exe mutesysvolume 0",
            mac="osascript -e 'set volume output muted false'",
            linux="amixer -q -D pulse sset Master unmute"
        )
        return "System unmuted."

    def _volume_up(self) -> str:
        self._run_cmd(
            windows="nircmd.exe changesysvolume 6554",
            mac="osascript -e 'set volume output volume (output volume of (get volume settings) + 10)'",
            linux="amixer -q -D pulse sset Master 10%+"
        )
        return "Volume increased."

    def _volume_down(self) -> str:
        self._run_cmd(
            windows="nircmd.exe changesysvolume -6554",
            mac="osascript -e 'set volume output volume (output volume of (get volume settings) - 10)'",
            linux="amixer -q -D pulse sset Master 10%-"
        )
        return "Volume decreased."

    def _lock_screen(self) -> str:
        self._run_cmd(
            windows="rundll32.exe user32.dll,LockWorkStation",
            mac="pmset displaysleepnow",
            linux="gnome-screensaver-command -l"
        )
        return "Screen locked."

    def _run_cmd(self, windows="", mac="", linux=""):
        try:
            if "windows" in self.os:
                cmd = windows
            elif "darwin" in self.os:
                cmd = mac
            else:
                cmd = linux
            if cmd:
                subprocess.Popen(cmd, shell=True)
        except Exception as e:
            logger.error(f"System command error: {e}")
