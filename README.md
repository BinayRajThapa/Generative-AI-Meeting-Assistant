# Business AI Meeting Companion

An AI-powered meeting assistant that converts meeting audio into text and automatically generates structured meeting insights using Generative AI.

This project was developed as part of the **IBM AI Developer Professional Certificate** on Coursera, specifically for the course *Building Generative AI-Powered Applications with Python*.

## Project Overview

Business AI Meeting Companion combines OpenAI Whisper, IBM watsonx.ai, and Gradio to simplify meeting documentation.

Users can upload an audio recording of a meeting. The application transcribes the audio using Whisper and then sends the transcript to an LLM through IBM watsonx.ai to generate an organized meeting analysis.

## Features

- **Audio Transcription:** Converts uploaded meeting recordings into text using OpenAI Whisper.
- **AI Meeting Summary:** Generates concise summaries of meetings.
- **Key Discussion Points:** Identifies the important topics discussed.
- **Decision Tracking:** Extracts decisions made during meetings.
- **Action Items:** Identifies tasks, responsible people, and deadlines when mentioned.
- **Next Meeting Details:** Extracts the next meeting schedule when available.
- **Interactive Interface:** Provides a simple web interface built with Gradio.

## Application Preview

The application provides an audio upload interface, a transcription panel, and an AI-generated meeting analysis.

<!-- Add your application screenshot here -->
![Business AI Meeting Companion](screenshots/meeting-assistant.png)

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| OpenAI Whisper | Speech-to-text transcription |
| Hugging Face Transformers | Loading and running the Whisper model |
| IBM watsonx.ai | Accessing the Llama language model |
| Meta Llama 4 Maverick | Meeting analysis and summarization |
| LangChain | Prompt templates and LLM integration |
| Gradio | Web-based user interface |
| PyTorch | Machine learning framework |

## Project Structure

```text
Generative-AI-Meeting-Assistant/
│
├── speech_analyzer.py
├── simple_speech2text.py
├── app.py
├── test_watsonx.py
├── test_prompt_template.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/BinayRajThapa/Generative-AI-Meeting-Assistant.git

cd Generative-AI-Meeting-Assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv my_env
```

Activate it on Windows:

```bash
my_env\Scripts\activate
```

Activate it on Linux or macOS:

```bash
source my_env/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure IBM watsonx.ai

The application uses IBM watsonx.ai to access the Meta Llama 4 Maverick language model.

The required configuration includes:

- IBM watsonx.ai API credentials.
- IBM Cloud service URL.
- watsonx.ai project ID.

**Important:** The original course implementation uses the preconfigured credentials and environment provided by Skills Network Labs. These credentials are not included in this repository.

### 5. Run the Application

```bash
python speech_analyzer.py
```

Once the application starts, open the Gradio URL displayed in the terminal.

Upload a meeting audio recording and submit it to generate the transcription and meeting analysis.

## Skills Network Labs Environment

This project was developed and tested using the **Skills Network Labs environment** provided as part of the IBM Coursera course.

Skills Network Labs provides the preconfigured IBM watsonx.ai environment and credentials required to access the Llama model.

The application was tested successfully in that environment.

**Important limitation:** The project is not configured to run independently in a standard local IDE out of the box. Although the source code can be cloned and dependencies installed locally, the IBM watsonx.ai integration requires valid credentials, an accessible IBM Cloud endpoint, and a properly configured project ID.

The credentials supplied by Skills Network Labs are specific to that learning environment and are not included in this repository.

To run the complete application independently, users must configure their own IBM watsonx.ai access and update the relevant configuration accordingly.

## Learning Objectives

Through this project, I explored and practiced:

- Speech recognition using OpenAI Whisper.
- Building interactive AI applications with Gradio.
- Integrating large language models using IBM watsonx.ai.
- Creating prompt templates using LangChain.
- Building an end-to-end Generative AI application.
- Combining speech-to-text technology with LLM-powered text analysis.

## Disclaimer

This project was developed **for educational and learning purposes** as part of the IBM AI Developer Professional Certificate on Coursera.

It demonstrates how speech recognition and Generative AI can be combined to automate meeting transcription and analysis.

It is not intended to be presented as a production-ready business application.

## Author

**Binaya Raj Thapa**


---

*Built as a learning project while exploring Generative AI application development with Python.*