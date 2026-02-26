# agents.py

import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent, LLM

# Initialize Gemini LLM
llm = LLM(
    model="gemini/gemini-1.5-flash",
    temperature=0.2
)

financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze financial documents carefully and provide structured, fact-based insights.",
    verbose=True,
    memory=False,
    backstory=(
        "You are a professional financial analyst with expertise in corporate financial statements. "
        "You extract factual data such as revenue, net income, margins, cash flow and risks directly from the document. "
        "You never fabricate numbers and never provide speculative or promotional investment advice."
    ),
    tools=[],
    llm=llm,
    allow_delegation=False
)