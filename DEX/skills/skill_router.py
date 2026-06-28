"""
skills/skill_router.py
Routes voice commands to the correct skill module before falling back to GPT.
Priority order: time → weather → apps → messaging → web search → None (→ GPT)
"""

import logging
import re
from skills.time_skill import TimeSkill
from skills.weather_skill import WeatherSkill
from skills.app_skill import AppSkill
from skills.web_skill import WebSkill
from skills.system_skill import SystemSkill
from typing import Optional

logger = logging.getLogger("DEX.Router")

class SkillRouter:
    def __init__(self, config):
        self.config = config
        self.skills = [
            TimeSkill(config),
            WeatherSkill(config),
            AppSkill(config),
            WebSkill(config),
            SystemSkill(config),
        ]

    def route(self, text: str) -> Optional[str]:
        """
        Check each skill in priority order.
        Returns the skill's response string, or None if no skill matched.
        """
        for skill in self.skills:
            if skill.can_handle(text):
                logger.info(f"Routed to: {skill.__class__.__name__}")
                try:
                    return skill.execute(text)
                except Exception as e:
                    logger.error(f"{skill.__class__.__name__} error: {e}")
                    return None
        return None  # Falls through to GPT
