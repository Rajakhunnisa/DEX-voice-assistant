"""
skills/web_skill.py
Opens a browser search for the user's query.
Uses Wikipedia API for quick factual lookups.
"""

import logging
import webbrowser
import requests
import re
from typing import Optional

logger = logging.getLogger("DEX.WebSkill")

TRIGGERS = ["search", "google", "look up", "find", "who is", "what is", "wikipedia"]

class WebSkill:
    def __init__(self, config):
        self.config = config

    def can_handle(self, text: str) -> bool:
        return any(t in text for t in TRIGGERS)

    def execute(self, text: str) -> str:
        query = self._extract_query(text)
        if not query:
            return "What would you like me to search for?"

        # Wikipedia quick-answer attempt
        if "who is" in text or "what is" in text or "wikipedia" in text:
            result = self._wikipedia_summary(query)
            if result:
                return result

        # Fall back to opening browser
        url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(url)
        return f"Opening a search for {query}."

    def _extract_query(self, text: str) -> Optional[str]:
        for trigger in TRIGGERS:
            text = text.replace(trigger, "").strip()
        text = re.sub(r'^(for|about|on)\s+', '', text)
        return text.strip() or None

    def _wikipedia_summary(self, query: str) -> Optional[str]:
        try:
            resp = requests.get(
                "https://en.wikipedia.org/api/rest_v1/page/summary/" + query.replace(" ", "_"),
                timeout=4
            )
            if resp.status_code == 200:
                data = resp.json()
                extract = data.get("extract", "")
                # Return first sentence only
                sentence = extract.split(". ")[0]
                return sentence + "." if sentence else None
        except Exception as e:
            logger.debug(f"Wikipedia error: {e}")
        return None
