# Installation and Setup Guide

## 1. Requirements

- Windows 10 or Windows 11
- Python 3.10 or later (Python 3.13 was used during development)
- Git
- Working microphone
- Internet connection
- Google Gemini API key
- Tesseract OCR

## 2. Clone the Repository

```powershell
git clone https://github.com/shradha2247/scogo-computer-use-agent.git
cd scogo-computer-use-agent
```

## 3. Create a Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

## 4. Install Python Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 5. Install Tesseract OCR

Install Tesseract OCR for Windows.

The development setup used:

`C:\Program Files\Tesseract-OCR\tesseract.exe`

If Tesseract is installed in a different location, update the executable path in `agent/screen_reader.py`.

Verify installation:

```powershell
tesseract --version
```

## 6. Configure Gemini API

Create a local `.env` file in the project root.

Add:

```text
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace the placeholder with your own API key.

Never commit `.env` or share your API key publicly.

## 7. Run the Agent

Activate the virtual environment and run:

```powershell
python agent/voice_agent.py
```

Allow microphone access if Windows requests permission.

## 8. Supported Operations

The current prototype has been tested with selected workflows:

- Open Notepad.
- Open Calculator.
- Open Chrome.
- Enter text into Notepad.
- Search the web using Chrome.
- Read visible screen text.

Support is limited to the actions implemented in the current code.

## 9. Troubleshooting

### Microphone not working
Check Windows microphone permissions and confirm that the correct recording device is available.

### Gemini API errors
Check your internet connection and verify that `GEMINI_API_KEY` is correctly configured in `.env`.

### Tesseract not found
Confirm that Tesseract OCR is installed and that the executable path in `screen_reader.py` is correct.

### Application does not open
Check whether the application is installed and available through Windows.

## 10. Current Limitations

This is a proof-of-concept project. Performance, reliability, and compatibility may vary depending on the system and environment.
