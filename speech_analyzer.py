
import warnings
import torch
import gradio as gr

from transformers import pipeline
from transformers.utils import logging as hf_logging

from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from langchain_ibm import WatsonxLLM
from langchain_core.prompts import PromptTemplate


# Suppress unnecessary warnings
hf_logging.set_verbosity_error()
warnings.filterwarnings("ignore")


# --------------------------------------------------
# 1. Initialize Whisper speech recognition model
# --------------------------------------------------

print("Loading Whisper model...")

whisper_pipe = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-tiny.en",
    chunk_length_s=30,
)

print("Whisper model loaded successfully!")


# --------------------------------------------------
# 2. Initialize IBM watsonx.ai Llama model
# --------------------------------------------------

print("Connecting to IBM watsonx.ai...")

params = {
    GenParams.MAX_NEW_TOKENS: 700,
    GenParams.TEMPERATURE: 0.1,
}

llama_model = WatsonxLLM(
    model_id="meta-llama/llama-4-maverick-17b-128e-instruct-fp8",
    url="https://us-south.ml.cloud.ibm.com",
    params=params,
    project_id="skills-network",
)

print("IBM watsonx.ai connected successfully!")


# --------------------------------------------------
# 3. Create meeting analysis prompt
# --------------------------------------------------

template = """
You are a professional AI meeting assistant.

Analyze the meeting transcript below.

Provide your response using exactly these sections:

1. Meeting Summary
Write a concise summary of the meeting.

2. Key Discussion Points
List the important topics discussed.

3. Decisions Made
List the decisions agreed upon.

4. Action Items and Deadlines
Identify tasks, responsible people, and deadlines.
If these are not specified, write "Not specified".

5. Next Meeting
Mention the next meeting date and time if available.
If not available, write "Not specified".

Important:
- Use only information from the transcript.
- Do not invent names, discussions, decisions, or deadlines.
- Do not repeat the transcript.
- Keep the response clear and concise.

Meeting Transcript:
{context}
"""

prompt = PromptTemplate(
    input_variables=["context"],
    template=template,
)

prompt_to_llm = prompt | llama_model


# --------------------------------------------------
# 4. Process uploaded meeting audio
# --------------------------------------------------

def analyze_meeting(audio_file):

    if audio_file is None:
        return "Please upload an audio file.", ""

    try:
        print("Transcribing audio...")

        transcription = whisper_pipe(
            audio_file,
            batch_size=8
        )["text"]

        if not transcription.strip():
            return "No speech detected.", ""

        print("Generating meeting analysis...")

        analysis = prompt_to_llm.invoke({
            "context": transcription
        })

        return transcription, analysis

    except Exception as error:
        print("Error:", error)
        return f"An error occurred: {error}", ""


# --------------------------------------------------
# 5. Create Gradio interface
# --------------------------------------------------

audio_input = gr.Audio(
    sources=["upload"],
    type="filepath",
    label="Upload Meeting Audio"
)

transcription_output = gr.Textbox(
    label="Meeting Transcription",
    lines=10,
    placeholder="Your meeting transcription will appear here..."
)

analysis_output = gr.Markdown(
    label="AI Meeting Analysis"
)

iface = gr.Interface(
    fn=analyze_meeting,
    inputs=audio_input,
    outputs=[
        transcription_output,
        analysis_output
    ],
    title="Business AI Meeting Companion",
    description=(
        "Upload your meeting audio to generate "
        "an automatic transcription and AI-powered "
        "meeting summary, key points, decisions, "
        "and action items."
    ),
)


# --------------------------------------------------
# 6. Launch application
# --------------------------------------------------

if __name__ == "__main__":

    print("Starting Business AI Meeting Companion...")

    iface.launch(
        server_name="0.0.0.0",
        server_port=7860
    )
