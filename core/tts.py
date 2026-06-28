"""
core/tts.py
Text-to-Speech engine.
Primary: gTTS (Google Text-to-Speech, natural voice)
Fallback: pyttsx3 (offline, no internet required)
"""

import logging
import os
import tempfile

logger = logging.getLogger("DEX.TTS")

class TextToSpeech:
    def __init__(self, config):
        self.config = config
        self.engine_type = config.tts_engine  # "gtts" or "pyttsx3"
        self._pyttsx3_engine = None
        if self.engine_type == "pyttsx3":
            self._init_pyttsx3()

    def _init_pyttsx3(self):
        try:
            import pyttsx3
            self._pyttsx3_engine = pyttsx3.init()
            self._pyttsx3_engine.setProperty("rate", 175)
            self._pyttsx3_engine.setProperty("volume", 1.0)
            voices = self._pyttsx3_engine.getProperty("voices")
            # Prefer female voice if available
            for voice in voices:
                if "female" in voice.name.lower() or "zira" in voice.name.lower():
                    self._pyttsx3_engine.setProperty("voice", voice.id)
                    break
        except Exception as e:
            logger.error(f"pyttsx3 init failed: {e}")

    def speak(self, text: str):
        """Speak the given text aloud."""
        if not text:
            return
        logger.info(f"TTS: {text[:80]}{'...' if len(text) > 80 else ''}")
        try:
            if self.engine_type == "gtts":
                self._speak_gtts(text)
            else:
                self._speak_pyttsx3(text)
        except Exception as e:
            logger.error(f"TTS error: {e}")
            # Silent fallback — don't crash the app
            print(f"[DEX] {text}")

    def _speak_gtts(self, text: str):
        from gtts import gTTS
        import pygame

        tts = gTTS(text=text, lang="en", slow=False)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
            tmp_path = f.name
            tts.save(tmp_path)

        try:
            pygame.mixer.init()
            pygame.mixer.music.load(tmp_path)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(10)
        finally:
            pygame.mixer.quit()
            os.unlink(tmp_path)

    def _speak_pyttsx3(self, text: str):
        if self._pyttsx3_engine:
            self._pyttsx3_engine.say(text)
            self._pyttsx3_engine.runAndWait()
        else:
            print(f"[DEX] {text}")
