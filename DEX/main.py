"""
DEX - Personal Voice Assistant
================================
An advanced, privacy-focused voice assistant powered by GPT-3.5-Turbo.
Inspired by Siri/Alexa but fully local-configurable and extensible.

Author: Rajakhunnisa Shaik
"""

import sys
import signal
import logging
from core.assistant import DEXAssistant
from utils.logger import setup_logger
from utils.config import Config

def handle_exit(sig, frame):
    print("\n[DEX] Shutting down gracefully. Goodbye!")
    sys.exit(0)

def main():
    setup_logger()
    logger = logging.getLogger("DEX")

    signal.signal(signal.SIGINT, handle_exit)

    config = Config()
    if not config.validate():
        logger.error("Invalid configuration. Please check your .env file.")
        sys.exit(1)

    logger.info("Starting DEX Personal Voice Assistant...")
    print("\n🤖 DEX is online. Say 'Hey DEX' or press Enter to speak.\n")

    assistant = DEXAssistant(config)
    assistant.run()

if __name__ == "__main__":
    main()
