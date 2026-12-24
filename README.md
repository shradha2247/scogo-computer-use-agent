# Scogo Computer-Use AI Agent

A voice-controlled desktop automation prototype that interprets natural-language instructions, plans computer actions using an LLM, and executes approved actions on Windows.

## Overview

This project explores how an AI agent can interact with a desktop through voice commands, screen observation, and automated actions.

The system combines speech recognition, LLM-based instruction planning, desktop automation, and OCR-based screen feedback in one workflow.

## Features

- **Voice input:** Converts spoken instructions into text using Faster-Whisper.
- **AI planning:** Uses Google Gemini to interpret instructions and generate structured action plans.
- **Human approval:** Presents planned actions for user approval before execution.
- **Desktop automation:** Supports selected Windows applications using PyAutoGUI and process/window checks.
- **Screen reading:** Extracts visible text using Tesseract OCR.
- **Screen observation:** Captures screen frames and detects visual changes using MSS and OpenCV.
- **Basic action verification:** Uses window and OCR checks to verify selected outcomes.

## Tech Stack

- Python
- Faster-Whisper
- Google Gemini API
- PyAutoGUI
- OpenCV
- Tesseract OCR
- MSS
- PyGetWindow
- SoundDevice
- NumPy

## Project Structure

```text
scogo-computer-use-agent/
├── agent/
│   ├── brain.py
│   ├── executor.py
│   ├── listener.py
│   ├── observer.py
│   ├── orchestrator.py
│   ├── screen_reader.py
│   ├── test_agent.py
│   └── voice_agent.py
├── benchmarks/
├── config/
└── tests/
```

## Current Scope

The prototype has been tested with selected workflows, including launching Notepad and Calculator, entering text into Notepad, performing a Chrome search, and reading visible screen content.

## Setup

This project currently targets Windows.

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install the dependencies listed in `requirements.txt`.
4. Create a `.env` file and configure your Gemini API key.
5. Run the voice agent.

```powershell
git clone https://github.com/shradha2247/scogo-computer-use-agent.git
cd scogo-computer-use-agent

python -m venv venv
.\venv\Scripts\Activate.ps1

pip install -r requirements.txt
python agent/voice_agent.py
```

Configure your `.env` file locally:

```text
GEMINI_API_KEY=your_api_key_here
```

Never commit API keys or `.env` files.

## Limitations and Future Improvements

- Improve speech recognition in noisy environments.
- Measure and optimize end-to-end execution latency.
- Strengthen validation of LLM-generated action plans.
- Improve application targeting beyond fixed window-title and coordinate-based interactions.
- Add more robust error handling and recovery.
- Improve screen understanding and action verification.
- Expand automated testing and benchmarking.

**Note:** This is a proof-of-concept project. The sub-one-second latency target has not yet been independently benchmarked or established.

## Disclaimer

The agent is designed for controlled desktop automation. Review and approve actions before execution. Avoid using it with sensitive information or unrestricted system access.
