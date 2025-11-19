import os
from dotenv import load_dotenv
load_dotenv()
AZURE_API_KEY = os.getenv("AZURE_API_KEY")
AZURE_ENDPOINT = os.getenv("AZURE_ENDPOINT")
AZURE_API_VERSION = os.getenv("AZURE_API_VERSION")
from crewai import LLM

azure_llm = LLM(
 model = "azure/gpt4o" ,
)