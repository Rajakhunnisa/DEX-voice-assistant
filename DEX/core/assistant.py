"""
core/assistant.py
Core orchestration engine for DEX voice assistant.
Manages the listen → understand → respond → act pipeline.
"""

import logging
import time
from core.listener import SpeechListener
from core.tts import TextToSpeech
from core.gpt_engine import GPTEngine
from skills.skill_router import SkillRouter

logger = logging.getLogger("DEX.Assistant")

WAKE_WORDS = ["hey dex", "ok dex", "dex"]

class DEXAssistant:
    def __init__(self, config):
        self.config = config
        self.listener = SpeechListener(config)
        self.tts = TextToSpeech(config)
        self.gpt = GPTEngine(config)
        self.router = SkillRouter(config)
        self.conversation_history = []
        self.is_listening = False

    def greet(self):
        self.tts.speak("Hello! I'm DEX, your personal voice assistant. How can I help you today?")

    def process_command(self, text: str) -> str:
        """
        Main pipeline:
        1. Try to route to a specialized skill (weather, apps, messages, etc.)
        2. Fall back to GPT-3.5-Turbo for general queries
        """
        text_lower = text.lower().strip()
        logger.info(f"Processing command: {text}")

        # Try skill router first (fast, deterministic)
        skill_response = self.router.route(text_lower)
        if skill_response:
            return skill_response

        # Fall back to GPT with conversation memory
        self.conversation_history.append({"role": "user", "content": text})
        response = self.gpt.chat(self.conversation_history)
        self.conversation_history.append({"role": "assistant", "content": response})

        # Keep history bounded (last 10 exchanges = 20 messages)
        if len(self.conversation_history) > 20:
            self.conversation_history = self.conversation_history[-20:]

        return response

    def run(self):
        self.greet()
        while True:
            try:
                print("🎙️  Listening... (Ctrl+C to quit)")
                audio_text = self.listener.listen()

                if not audio_text:
                    continue

                # Wake word detection
                lower = audio_text.lower()
                if not any(w in lower for w in WAKE_WORDS):
                    # In always-on mode, process everything; otherwise filter
                    if self.config.wake_word_required:
                        logger.debug("No wake word detected, skipping.")
                        continue

                # Strip wake word from command
                command = lower
                for w in WAKE_WORDS:
                    command = command.replace(w, "").strip()

                if not command:
                    self.tts.speak("Yes? How can I help?")
                    continue

                print(f"📝 You said: {command}")
                response = self.process_command(command)
                print(f"🤖 DEX: {response}\n")
                self.tts.speak(response)

            except KeyboardInterrupt:
                break
            except Exception as e:
                logger.error(f"Unexpected error: {e}")
                self.tts.speak("Sorry, something went wrong. Please try again.")
                time.sleep(1)
