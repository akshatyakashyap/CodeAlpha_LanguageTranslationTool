# CodeAlpha_LanguageTranslationTool

**CodeAlpha AI Internship – Task 1: Language Translation Tool**

A desktop app (Python + Tkinter) that translates text between languages using the Google Translate API (via `deep-translator`, no API key needed).

## Features
- Text box to enter input, with **source** (incl. *auto detect*) and **target** language dropdowns
- Sends text to the Google Translate API and shows the translated result clearly
- Swap languages button
- **Copy** button and **text-to-speech** (gTTS) for the translated text
- Non-blocking UI (network calls run in background threads) and friendly error messages

## Project structure
```
app.py          # Tkinter GUI
translator.py   # translation logic / API wrapper
speech.py       # text-to-speech
tests/          # unit tests
requirements.txt
```

## Setup
```bash
git clone https://github.com/<your-username>/CodeAlpha_LanguageTranslationTool.git
cd CodeAlpha_LanguageTranslationTool
python -m venv venv
venv\Scripts\activate        # Windows  (macOS/Linux: source venv/bin/activate)
pip install -r requirements.txt
python app.py
```
Requires Python 3.8+ and an internet connection. On Linux you may need `sudo apt install python3-tk`.

## Run tests
```bash
python -m unittest discover tests
```

## Tech stack
Python, Tkinter, deep-translator (Google Translate), gTTS
