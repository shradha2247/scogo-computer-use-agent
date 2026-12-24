# Known Issues and Future Improvements

This document records the current limitations of the Scogo Computer-Use AI Agent prototype.

## 1. Speech Recognition

**Current limitation:**
- Short recording windows may cut off longer instructions.
- Background noise can affect transcription accuracy.
- Silence or unclear speech may produce empty or incorrect transcripts.

**Possible improvements:**
- Implement voice activity detection.
- Add configurable recording duration.
- Introduce confidence-based confirmation for unclear instructions.

## 2. LLM Instruction Planning

**Current limitation:**
- Natural-language instructions can be ambiguous.
- LLM responses may be malformed or contain unsupported actions.
- Prompt instructions alone cannot guarantee safe output.

**Possible improvements:**
- Validate plans using strict schemas.
- Reject invalid action parameters.
- Add tests for unexpected model responses.

## 3. Desktop Automation

**Current limitation:**
- Window focus and screen coordinates can vary.
- Application startup times are unpredictable.
- Automation is currently limited to selected applications.

**Possible improvements:**
- Use Windows accessibility APIs.
- Improve target-window verification.
- Add timeout and recovery mechanisms.

## 4. Screen Reading

**Current limitation:**
- OCR can misinterpret small or low-contrast text.
- Dynamic screen content can affect recognition.
- Text extraction does not provide complete semantic understanding.

**Possible improvements:**
- Improve image preprocessing.
- Use region-based OCR.
- Add confidence and uncertainty reporting.

## 5. Performance

**Current limitation:**
- End-to-end latency has not been benchmarked.
- Speech recognition and remote LLM requests contribute processing overhead.
- Screen verification adds additional execution time.

**Possible improvements:**
- Profile each processing stage.
- Measure median and p90 latency.
- Optimize the largest measured bottlenecks.

## 6. Safety and Privacy

**Current limitation:**
- Screen content may contain sensitive information.
- Remote LLM processing requires careful data handling.
- User approval does not guarantee that an action is harmless.

**Possible improvements:**
- Minimize screen data sent to external services.
- Add sensitive-data redaction.
- Introduce stronger confirmation for high-impact actions.
- Maintain clear execution logs without storing private content.

## 7. Future Development Priorities

1. Improve reliability of speech recognition.
2. Strengthen action-plan validation.
3. Improve desktop interaction accuracy.
4. Implement structured performance benchmarking.
5. Expand automated tests.
6. Improve privacy and safety controls.

## Project Status

The current implementation is a functional proof of concept. These limitations represent areas for further engineering and testing, rather than features that have already been completed.
