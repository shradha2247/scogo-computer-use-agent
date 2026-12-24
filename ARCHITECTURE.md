# System Architecture

## 1. Overview

The Scogo Computer-Use AI Agent is a Python-based prototype that enables users to interact with selected Windows desktop applications through natural-language voice commands.

The system follows a pipeline consisting of speech capture, transcription, instruction understanding, action planning, user approval, execution, and visual verification.

## 2. System Workflow

```text
User Voice Command
        |
        v
Microphone Input
        |
        v
Faster-Whisper
(Speech-to-Text)
        |
        v
Gemini LLM
(Instruction Understanding)
        |
        v
Structured Action Plan
        |
        v
User Approval
        |
        v
Action Executor
        |
        +-------------------+
        |                   |
        v                   v
Desktop Automation      Screen Reading
(PyAutoGUI)             (Tesseract OCR)
        |                   |
        +---------+---------+
                  |
                  v
          Action Verification
```

## 3. Core Components

### 3.1 Voice Listener — listener.py

Captures audio from the microphone and converts spoken instructions into text using Faster-Whisper.

Responsibilities:
- Record microphone input.
- Perform speech-to-text transcription.
- Filter silence and unsupported input.
- Return recognized text to the main agent.

### 3.2 Instruction Planner — brain.py

Uses the Google Gemini API to interpret the user's natural-language instruction and generate a structured action plan.

Responsibilities:
- Understand user intent.
- Identify supported actions.
- Generate ordered action steps.
- Return structured output for execution.

The planner is constrained to a predefined set of supported actions.

### 3.3 Action Executor — executor.py

Executes approved actions on the Windows desktop.

Responsibilities:
- Launch supported applications.
- Perform selected desktop interactions.
- Enter text into supported applications.
- Trigger screen-reading operations.
- Return execution status.

PyAutoGUI and Windows process/window checks support desktop interaction.

### 3.4 Screen Reader — screen_reader.py

Uses Tesseract OCR, OpenCV, and MSS to capture and extract visible screen text.

Responsibilities:
- Capture the desktop.
- Preprocess screenshots.
- Extract visible text.
- Return OCR output for inspection.

### 3.5 Screen Observer — observer.py

Continuously captures screen frames in a background thread and detects visual changes using OpenCV.

Responsibilities:
- Capture periodic screenshots.
- Maintain the latest screen frame.
- Detect changes between frames.
- Provide screen context to the agent.

### 3.6 Main Voice Agent — voice_agent.py

Coordinates the interaction between the listener, planner, executor, observer, and screen reader.

Responsibilities:
- Start and stop screen observation.
- Receive voice instructions.
- Obtain screen context.
- Request an action plan.
- Present actions for user approval.
- Execute approved actions.
- Verify selected outcomes.
- Handle stop commands and shutdown.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Speech recognition | Faster-Whisper |
| LLM planning | Google Gemini API |
| Desktop automation | PyAutoGUI |
| Window management | PyGetWindow |
| Screen capture | MSS |
| Image processing | OpenCV, NumPy |
| OCR | Tesseract |
| Audio input | SoundDevice, SciPy |

## 5. Human-in-the-Loop Design

Before executing a generated action plan, the agent presents the proposed actions to the user and requests approval.

This design provides a human checkpoint between AI-generated planning and desktop execution.

It is a foundational safeguard, not a guarantee that every action is safe or correct.

## 6. Current Architectural Limitations

- Speech recognition can be affected by background noise and recording duration.
- LLM-generated plans require strict validation.
- Desktop interactions depend partly on application windows and screen coordinates.
- OCR output can contain recognition errors.
- Visual change detection does not provide full semantic screen understanding.
- The supported application and action set is limited.
- End-to-end latency has not yet been benchmarked against the sub-one-second target.

## 7. Future Improvements

- Add stricter structured-output validation.
- Improve speech capture and transcription confidence handling.
- Introduce accessibility-based UI automation.
- Add stronger action verification and recovery.
- Implement structured performance monitoring.
- Improve privacy controls and sensitive-data handling.
- Expand automated testing and application support.
