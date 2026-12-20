
import warnings
import torch
import gradio as gr

from transformers import pipeline
from transformers.utils import logging as hf_logging

# Suppress unnecessary warnings and logs
hf_logging.set_verbosity_error()
warnings.filterwarnings("ignore")

# Initialize the Whisper speech recognition pipeline
print("Loading Whisper model...")

pipe = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-tiny.en",
    chunk_length_s=30,
)

print("Whisper model loaded successfully!")


# Transcribe uploaded audio
def transcript_audio(audio_file):
    if audio_file is None:
        return "Please upload an audio file."

    result = pipe(audio_file, batch_size=8)["text"]

    return result


# Gradio input and output components
audio_input = gr.Audio(
    sources=["upload"],
    type="filepath",
    label="Upload Audio"
)

output_text = gr.Textbox(
    label="Transcription",
    lines=10,
    placeholder="Your transcription will appear here..."
)


# Create Gradio interface
iface = gr.Interface(
    fn=transcript_audio,
    inputs=audio_input,
    outputs=output_text,
    title="AI Meeting Assistant - Audio Transcription",
    description="Upload an audio file and let Whisper convert speech into text."
)


# Launch application
if __name__ == "__main__":
    iface.launch(
        server_name="127.0.0.1",
        server_port=7860
    )
