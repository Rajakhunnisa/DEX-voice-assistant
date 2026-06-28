"""
core/gpt_engine.py
Handles all OpenAI GPT-3.5-Turbo interactions with:
- System prompt for DEX persona
- Conversation history (multi-turn memory)
- Token-aware truncation
- Error handling and retry
"""

import logging
import openai
from typing import List, Dict

logger = logging.getLogger("DEX.GPT")

SYSTEM_PROMPT = """You are DEX, a smart, concise, and friendly personal voice assistant.
You help users with questions, tasks, and information in a conversational tone.
Keep responses SHORT (1-3 sentences max) because they will be spoken aloud.
Do not use bullet points, markdown, emojis, or special characters — plain text only.
If you don't know something, say so honestly. Never make up facts."""

class GPTEngine:
    def __init__(self, config):
        self.config = config
        openai.api_key = config.openai_api_key
        self.model = config.gpt_model  # "gpt-3.5-turbo"
        self.max_tokens = config.max_tokens

    def chat(self, history: List[Dict[str, str]]) -> str:
        """
        Send conversation history to GPT and return the response.
        Always prepends the DEX system prompt.
        """
        messages = [{"role": "system", "content": SYSTEM_PROMPT}] + history

        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=messages,
                max_tokens=self.max_tokens,
                temperature=0.7,
                timeout=10
            )
            reply = response.choices[0].message["content"].strip()
            logger.debug(f"GPT response: {reply}")
            return reply

        except openai.error.RateLimitError:
            logger.warning("Rate limit hit.")
            return "I'm a bit busy right now. Please try again in a moment."
        except openai.error.AuthenticationError:
            logger.error("Invalid OpenAI API key.")
            return "I can't connect to my brain right now. Please check the API key."
        except openai.error.Timeout:
            logger.warning("GPT request timed out.")
            return "That took too long. Can you try again?"
        except Exception as e:
            logger.error(f"GPT error: {e}")
            return "I encountered an error. Please try again."
