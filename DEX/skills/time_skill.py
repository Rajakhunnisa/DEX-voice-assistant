"""
skills/time_skill.py
Handles time and date queries locally — no API needed.
"""

from datetime import datetime
from typing import Optional

TRIGGERS = ["time", "date", "day", "today", "what day", "what time"]

class TimeSkill:
    def __init__(self, config):
        self.config = config

    def can_handle(self, text: str) -> bool:
        return any(t in text for t in TRIGGERS)

    def execute(self, text: str) -> str:
        now = datetime.now()
        if "date" in text or "day" in text or "today" in text:
            return f"Today is {now.strftime('%A, %B %d, %Y')}."
        return f"The current time is {now.strftime('%I:%M %p')}."
