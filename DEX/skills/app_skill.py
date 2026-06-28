"""
skills/app_skill.py
Opens desktop applications by voice command.
Supports Windows, macOS, and Linux via subprocess.
"""

import logging
import subprocess
import platform
from typing import Optional

logger = logging.getLogger("DEX.AppSkill")

TRIGGERS = ["open", "launch", "start", "run"]

# App name → (windows_cmd, mac_cmd, linux_cmd)
APP_MAP = {
    "chrome":    ("start chrome",           "open -a 'Google Chrome'",   "google-chrome"),
    "firefox":   ("start firefox",          "open -a Firefox",           "firefox"),
    "spotify":   ("start spotify",          "open -a Spotify",           "spotify"),
    "notepad":   ("notepad",               "open -a TextEdit",          "gedit"),
    "calculator":("calc",                   "open -a Calculator",        "gnome-calculator"),
    "terminal":  ("start cmd",              "open -a Terminal",          "gnome-terminal"),
    "vscode":    ("code",                   "open -a 'Visual Studio Code'", "code"),
    "zoom":      ("start zoom",             "open -a zoom.us",           "zoom"),
    "slack":     ("start slack",            "open -a Slack",             "slack"),
    "explorer":  ("explorer",              "open ~",                    "nautilus"),
}

class AppSkill:
    def __init__(self, config):
        self.config = config
        self.os = platform.system().lower()

    def can_handle(self, text: str) -> bool:
        if not any(t in text for t in TRIGGERS):
            return False
        return any(app in text for app in APP_MAP)

    def execute(self, text: str) -> str:
        app_name = self._extract_app(text)
        if not app_name:
            return "I'm not sure which app you want to open."
        return self._launch(app_name)

    def _extract_app(self, text: str) -> Optional[str]:
        for app in APP_MAP:
            if app in text:
                return app
        return None

    def _launch(self, app_name: str) -> str:
        cmds = APP_MAP[app_name]
        if "windows" in self.os:
            cmd = cmds[0]
        elif "darwin" in self.os:
            cmd = cmds[1]
        else:
            cmd = cmds[2]

        try:
            subprocess.Popen(cmd, shell=True)
            return f"Opening {app_name.capitalize()} for you."
        except Exception as e:
            logger.error(f"App launch error: {e}")
            return f"I had trouble opening {app_name}."
