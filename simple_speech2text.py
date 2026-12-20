
import warnings
import torch
from transformers import pipeline
from transformers.utils import logging as hf_logging

# Suppress unnecessary warnings and logs
hf_logging.set_verbosity_error()
warnings.filterwarnings("ignore")

# Initialize the Whisper speech recognition pipeline
pipe = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-tiny.en",
    chunk_length_s=30,
)

# Audio file
audio_file = "downloaded_audio.mp3"

# Transcribe the audio
result = pipe(audio_file, batch_size=8)["text"]

# Display transcription
print("\n========== TRANSCRIPTION ==========\n")
print(result)
print("\n===================================")
