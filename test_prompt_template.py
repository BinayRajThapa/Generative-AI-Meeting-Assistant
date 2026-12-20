
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from langchain_ibm import WatsonxLLM
from langchain_core.prompts import PromptTemplate

# Model parameters
params = {
    GenParams.MAX_NEW_TOKENS: 700,
    GenParams.TEMPERATURE: 0.1,
}

# Initialize the IBM watsonx.ai Llama model
llama_model = WatsonxLLM(
    model_id="meta-llama/llama-4-maverick-17b-128e-instruct-fp8",
    url="https://us-south.ml.cloud.ibm.com",
    params=params,
    project_id="skills-network",
)

# Sample meeting transcript
transcript_txt = """
Good morning everyone. Today we discussed the progress of our website
development project. The frontend team has completed the login page
and dashboard. The backend team is still working on API integration.
We agreed that the backend team will finish the API integration by Friday.
The next meeting will be held on Monday at 10 AM.
"""

# Create the prompt template
template = """
Analyze the following meeting transcript.

Provide:
1. A short meeting summary.
2. The key discussion points.
3. Decisions made.
4. Action items and deadlines.
5. The next meeting schedule.

Meeting Transcript:
{context}
"""

prompt = PromptTemplate(
    input_variables=["context"],
    template=template
)

# Connect the prompt to the Llama model
prompt_to_llm = prompt | llama_model

# Generate the meeting analysis
result = prompt_to_llm.invoke({
    "context": transcript_txt
})

print("\n========== MEETING ANALYSIS ==========\n")
print(result)
print("\n======================================")
