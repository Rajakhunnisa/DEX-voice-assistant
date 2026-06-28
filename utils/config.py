"""
utils/config.py
Centralized configuration loader using python-dotenv.
All secrets stay in .env — never hardcoded.
"""

import os
import logging
from dotenv import load_dotenv

logger = logging.getLogger("DEX.Config")

class Config:
    def __init__(self, env_path: str = ".env"):
        load_dotenv(dotenv_path=env_path)
        self.openai_api_key   = os.getenv("OPENAI_API_KEY", "")
        self.weather_api_key  = os.getenv("WEATHER_API_KEY", "")
        self.default_city     = os.getenv("DEFAULT_CITY", "New York")
        self.gpt_model        = os.getenv("GPT_MODEL", "gpt-3.5-turbo")
        self.max_tokens       = int(os.getenv("MAX_TOKENS", "150"))
        self.tts_engine       = os.getenv("TTS_ENGINE", "gtts")  # "gtts" or "pyttsx3"
        self.wake_word_required = os.getenv("WAKE_WORD_REQUIRED", "false").lower() == "true"
        self.log_level        = os.getenv("LOG_LEVEL", "INFO")

    def validate(self) -> bool:
        if not self.openai_api_key:
            logger.error("OPENAI_API_KEY is missing in .env")
            return False
        return True
