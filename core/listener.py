"""
core/listener.py
Advanced speech-to-text listener with noise calibration and retry logic.
Uses Google Speech Recognition with fallback to Whisper API.
"""

import logging
import speech_recognition as sr
from typing import Optional

logger = logging.getLogger("DEX.Listener")

class SpeechListener:
    def __init__(self, config):
        self.config = config
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self._calibrate()

    def _calibrate(self):
        """Calibrate mic for ambient noise on startup."""
        logger.info("Calibrating microphone for ambient noise...")
        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1.5)
        logger.info("Calibration complete.")

    def listen(self, timeout: int = 5, phrase_limit: int = 10) -> Optional[str]:
        """
        Listen for speech and convert to text.
        Returns None if nothing is heard or recognition fails.
        """
        try:
            with self.microphone as source:
                audio = self.recognizer.listen(
                    source,
                    timeout=timeout,
                    phrase_time_limit=phrase_limit
                )
            return self._transcribe(audio)
        except sr.WaitTimeoutError:
            return None
        except Exception as e:
            logger.error(f"Listen error: {e}")
            return None

    def _transcribe(self, audio) -> Optional[str]:
        """Try Google STT first, fall back to Whisper if configured."""
        try:
            text = self.recognizer.recognize_google(audio)
            logger.debug(f"Google STT: {text}")
            return text
        except sr.UnknownValueError:
            logger.debug("Google STT could not understand audio.")
        except sr.RequestError as e:
            logger.warning(f"Google STT API error: {e}. Trying Whisper...")

        # Whisper fallback
        if self.config.openai_api_key:
            try:
                text = self.recognizer.recognize_whisper_api(
                    audio,
                    api_key=self.config.openai_api_key
                )
                logger.debug(f"Whisper STT: {text}")
                return text
            except Exception as e:
                logger.error(f"Whisper STT error: {e}")

        return None
