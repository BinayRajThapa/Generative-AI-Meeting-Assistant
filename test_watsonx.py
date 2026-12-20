
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from langchain_ibm import WatsonxLLM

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

# Test the model
response = llama_model.invoke(
    "How can we make meetings more productive? Give five practical tips."
)

print("\n========== LLAMA RESPONSE ==========\n")
print(response)
print("\n====================================")
