import os
from smolagents import CodeAgent, InferenceClientModel  
from tools import google_search 
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def create_agent(model_id: str = "Qwen/Qwen2.5-Coder-32B-Instruct"):
    """
    Initializes and returns a smolagents CodeAgent configured with the chosen LLM and SerpAPI tools.
    """
    hf_token = os.getenv("HF_TOKEN")
    if not hf_token:
        raise ValueError("HF_TOKEN missing from environment variables.")
    
    # Initialize Hugging Face Serverless Client
    model = InferenceClientModel(
        model_id=model_id,
        token=hf_token
    )

    # Build the CodeAgent, passing in our custom tool
    agent = CodeAgent(
        tools=[google_search],
        model=model,
        add_base_tools=False
    )

    return agent