# AI Virtual Assistant

A modular, voice-controlled virtual assistant built with Python 3.12+.

## Architecture

```
Voice Input --> Speech Recognition --> Command Router --> Execute Module --> Text-to-Speech
```

Rule-based commands always take priority. Unmatched queries are forwarded to Google Gemini AI.

## Project Structure

```
AI_Virtual_Assistant/
  main.py              -- Entry point
  assistant.py         -- Main assistant loop
  speech.py            -- Speech I/O facade
  command_router.py    -- Rule-based command routing
  config.py            -- Configuration from .env
  logger.py            -- Logging setup

  services/
    speech_to_text.py  -- Microphone to text (SpeechRecognition)
    text_to_speech.py  -- Text to audio (pyttsx3)
    wikipedia_service.py

  api/
    weather.py         -- OpenWeatherMap
    news.py            -- NewsAPI
    gemini_ai.py       -- Google Gemini (fallback)

  automation/
    apps.py            -- Launch desktop applications
    browser.py         -- URLs, Google, YouTube
    system.py          -- Volume, music, power

  utilities/
    battery.py         -- Battery status
    cpu.py             -- CPU usage
    memory.py          -- RAM usage
    screenshot.py      -- Screen capture

  logs/                -- Log files (auto-created)
  assets/              -- Screenshots and assets (auto-created)
```

## Setup

1. Clone the repository and navigate into the project directory.

2. Create a virtual environment (recommended):
   ```
   python -m venv venv
   venv\Scripts\activate
   ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

4. Copy the environment template and fill in your API keys:
   ```
   copy .env.example .env
   ```
   Edit `.env` and set:
   - `OPENWEATHER_API_KEY` -- from https://openweathermap.org/api
   - `NEWS_API_KEY` -- from https://newsapi.org/
   - `GEMINI_API_KEY` -- from https://aistudio.google.com/apikey
   - `MUSIC_DIR` -- path to your local music folder
   - `DEFAULT_CITY` -- default city for weather queries

5. Run:
   ```
   python main.py
   ```

## Supported Commands

| Category             | Example Phrases                                     |
|----------------------|-----------------------------------------------------|
| Time / Date          | "What time is it", "What is today's date"           |
| Weather              | "Weather in London", "What is the weather"          |
| News                 | "Tell me the news", "Headlines"                     |
| Wikipedia            | "Wikipedia Python programming"                      |
| YouTube              | "Play Bohemian Rhapsody on YouTube"                 |
| Google Search        | "Google machine learning"                           |
| Open Website         | "Open www.github.com"                               |
| Open Application     | "Open notepad", "Open calculator"                   |
| Music                | "Play music", "Play song"                           |
| Volume               | "Volume up", "Volume down", "Mute"                  |
| Battery              | "Battery status"                                    |
| CPU                  | "CPU usage"                                         |
| Memory               | "RAM usage", "Memory status"                        |
| Screenshot           | "Take a screenshot"                                 |
| Jokes                | "Tell me a joke"                                    |
| System Power         | "Shutdown", "Restart"                               |
| Exit                 | "Exit", "Quit", "Goodbye", "Bye"                    |
| Open-ended (Gemini)  | Any query not matching the above                    |

## Requirements

- Python 3.12 or newer
- A working microphone
- Internet connection (for speech recognition, APIs, and Gemini)
- Windows OS (for volume control and app launching)

## Logging

All activity is logged to `logs/assistant.log` with timestamps, module names, and severity levels. Console output shows INFO and above.

## Notes

- API keys are loaded from a `.env` file and are never hardcoded.
- Missing internet, microphone, or API keys are handled gracefully with informative messages.
- The `logs/` and `assets/` directories are created automatically on first run.
