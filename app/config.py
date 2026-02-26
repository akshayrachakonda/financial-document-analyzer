import os
from dotenv import load_dotenv
import google.generativeai as genai
from crewai import LLM

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in environment variables")

genai.configure(api_key=GOOGLE_API_KEY)

llm = LLM(
    model="gemini/gemini-1.5-flash",
    temperature=0.2,
)