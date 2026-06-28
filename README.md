# 🤖 DEX — Personal Voice Assistant

> A customizable, privacy-focused voice assistant powered by GPT-3.5-Turbo. An intelligent alternative to Siri and Alexa that runs on your own machine with your own API keys — no data sent to third-party servers.

---

## 📌 Overview

DEX (Dynamic EXecutive assistant) is a Python-based voice assistant that listens to spoken commands, processes them through a modular skill engine, and responds via natural text-to-speech. General queries fall through to OpenAI's GPT-3.5-Turbo for conversational AI responses with multi-turn memory.

This project was developed as a master's research initiative to demonstrate how open-source tooling and LLMs can replicate and extend the functionality of proprietary assistants (Siri, Alexa, Google Assistant) while keeping user data fully private.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🎙️ Speech Recognition | Google STT with Whisper API fallback |
| 🧠 GPT-3.5-Turbo | Conversational AI with multi-turn memory |
| 🌦️ Real-time Weather | OpenWeatherMap integration with city extraction |
| 🖥️ App Launcher | Open Chrome, Spotify, VS Code, Zoom by voice |
| 🔍 Web Search | Google search + Wikipedia quick answers |
| 🔊 System Control | Volume, mute, lock screen commands |
| ⏰ Time & Date | Instant local time/date — no API needed |
| 🔇 Dual TTS | gTTS (natural) or pyttsx3 (fully offline) |
| 🔐 Privacy-first | Your keys, your machine — no third-party logging |
| 🧩 Modular Skills | Add new skills in minutes with the skill interface |

---

## 🗂️ Project Structure

```
DEX/
├── main.py                  # Entry point
├── core/
│   ├── assistant.py         # Main orchestration loop
│   ├── listener.py          # Speech-to-text with noise calibration
│   ├── tts.py               # Text-to-speech (gTTS + pyttsx3)
│   └── gpt_engine.py        # GPT-3.5-Turbo with conversation memory
├── skills/
│   ├── skill_router.py      # Routes commands to the right skill
│   ├── time_skill.py        # Time and date queries
│   ├── weather_skill.py     # Real-time weather via OpenWeatherMap
│   ├── app_skill.py         # Desktop app launcher
│   ├── web_skill.py         # Google search + Wikipedia
│   └── system_skill.py      # Volume, lock screen, system controls
├── utils/
│   ├── config.py            # .env-based configuration
│   └── logger.py            # Structured logging (file + console)
├── tests/
│   └── test_skills.py       # Unit tests (pytest)
├── .env.example             # Environment variable template
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com/Rajakhunnisa/DEX-voice-assistant.git
cd DEX-voice-assistant
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure your API keys
```bash
cp .env.example .env
# Edit .env with your OPENAI_API_KEY and optionally WEATHER_API_KEY
```

### 5. Run DEX
```bash
python main.py
```

---

## 🗣️ Example Commands

```
"What time is it?"
"Hey DEX, weather in Austin"
"Open Spotify"
"Search for machine learning tutorials"
"Who is Alan Turing?"
"Volume up"
"Mute"
"What is the capital of France?"
"Tell me a fun fact about space"
```

---

## ⚙️ Configuration

Edit your `.env` file:

| Variable | Default | Description |
|---|---|---|
| `OPENAI_API_KEY` | — | Required. Your OpenAI key |
| `WEATHER_API_KEY` | — | Optional. OpenWeatherMap key |
| `DEFAULT_CITY` | New York | Fallback city for weather |
| `GPT_MODEL` | gpt-3.5-turbo | OpenAI model to use |
| `MAX_TOKENS` | 150 | Max GPT response length |
| `TTS_ENGINE` | gtts | `gtts` or `pyttsx3` |
| `WAKE_WORD_REQUIRED` | false | Require "Hey DEX" to activate |

---

## 🧪 Running Tests

```bash
pytest tests/ -v
```

---

## 🔧 Adding a New Skill

1. Create `skills/my_skill.py`:
```python
class MySkill:
    def __init__(self, config): self.config = config
    def can_handle(self, text: str) -> bool:
        return "my trigger word" in text
    def execute(self, text: str) -> str:
        return "My skill response"
```

2. Register it in `skills/skill_router.py`:
```python
from skills.my_skill import MySkill
# Add MySkill(config) to self.skills list
```

---

## 🛠️ Tech Stack

- **Language:** Python 3.10+
- **LLM:** OpenAI GPT-3.5-Turbo (`openai`)
- **Speech-to-Text:** Google STT + Whisper API (`SpeechRecognition`)
- **Text-to-Speech:** gTTS + pyttsx3 + pygame
- **Weather API:** OpenWeatherMap REST API
- **Config:** python-dotenv
- **Testing:** pytest

---

## 🔮 Roadmap

- [ ] GUI dashboard with PyQt or Tkinter
- [ ] SMS/email integration (Twilio, SMTP)
- [ ] Reminder and alarm scheduler
- [ ] Smart home device control (Philips Hue, etc.)
- [ ] GPT-4o upgrade for multimodal input
- [ ] Custom wake word training (Porcupine)

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.

---

## 👤 Author

**Rajakhunnisa Shaik**  
MS Computer Science — Texas Tech University  
[LinkedIn](https://linkedin.com/in/rajakhunnisas) | [GitHub](https://github.com/Rajakhunnisa)
