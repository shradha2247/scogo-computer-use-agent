
import sounddevice as sd
from scipy.io.wavfile import write
from faster_whisper import WhisperModel
import os

SAMPLE_RATE = 16000
DURATION = 3
FILENAME = "recording.wav"

# Load the model once, not every time we listen
print("Loading speech recognition model...")
model = WhisperModel("base", device="cpu", compute_type="int8")
print("Voice model ready!")


def listen_and_transcribe():
    print("\nListening... Speak your instruction.")

    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16"
    )
    sd.wait()
    import numpy as np

    audio_level = np.max(np.abs(audio.astype(np.int32)))

    print("Microphone audio level:", audio_level)

    write(FILENAME, SAMPLE_RATE, audio)

    print("Processing speech...")

    segments, info = model.transcribe(
    FILENAME,
    beam_size=1,
    language="en",
    vad_filter=True,
    condition_on_previous_text=False,
    no_speech_threshold=0.6,
    log_prob_threshold=-0.5,
    compression_ratio_threshold=2.0
)


    recognized_text = " ".join(
        segment.text.strip() for segment in segments
    ).strip()

    if os.path.exists(FILENAME):
        os.remove(FILENAME)

    print("Recognized instruction:", recognized_text)

    return recognized_text
