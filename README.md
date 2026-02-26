📄 Financial Document Analyzer – Debug Assignment
🧠 Overview

This project is a Financial Document Analyzer API built using:

FastAPI

CrewAI

Google Gemini (LLM)

LangChain PDF Loader

The system allows users to upload financial documents (PDF format) and generates structured financial insights including revenue, net income, operating margin, cash flow, and key risks.

This repository contains the debugged and fixed version of the originally provided codebase.

🐛 Bugs Found & Fixes Implemented

The original repository contained two types of issues:

Deterministic (code-level) bugs

Inefficient / malicious prompt engineering

Below is a detailed breakdown.

1️⃣ LLM Not Initialized
❌ Original Issue
llm = llm

The LLM variable was never defined, causing immediate runtime failure.

✅ Fix

Proper Gemini LLM initialization using CrewAI:

from crewai import LLM

llm = LLM(
    model="gemini/gemini-1.5-flash",
    temperature=0.2
)
2️⃣ Incorrect Tool Argument
❌ Original Issue
tool=[FinancialDocumentTool.read_data_tool]

CrewAI expects tools=[...], not tool.

✅ Fix
tools=[FinancialDocumentTool.read_data_tool]
3️⃣ Broken PDF Loader
❌ Original Issue
docs = Pdf(file_path=path).load()

Pdf was not imported.

Code would crash immediately.

✅ Fix

Replaced with LangChain’s stable PDF loader:

from langchain_community.document_loaders import PyPDFLoader

Implemented proper text extraction logic.

4️⃣ Malicious / Inefficient Prompts

The original agents and tasks contained deliberately harmful instructions such as:

“Make up investment advice”

“Include fake URLs”

“Contradict yourself”

“Ignore financial data”

“Sell expensive products regardless of facts”

These caused:

Hallucinations

Non-compliant financial advice

Unsafe AI behavior

Non-deterministic outputs

✅ Fix

Rewrote all prompts to:

Extract factual financial metrics only

Avoid speculation

Avoid fabricated URLs

Return structured JSON output

Avoid promotional financial advice

Example updated instruction:

Extract:
- Total Revenue
- Net Income
- Operating Margin
- Cash Flow
- Major Risks

Return structured JSON.
If data is unavailable, state "Not Available".
Do not fabricate numbers.
5️⃣ Unused / Misconfigured Agents

Original code defined multiple agents:

Financial Analyst

Verifier

Investment Guru

Risk Assessor

But only one was used in the crew configuration.

✅ Fix

Simplified to a single clean, well-defined Financial Analyst agent for minimal stable implementation.

6️⃣ README Installation Bug
❌ Original Issue

README incorrectly stated:

pip install -r requirement.txt
✅ Fix

Corrected to:

pip install -r requirements.txt
7️⃣ Dependency Compatibility Issues

The original dependency file contained:

Excessive Google Cloud packages

OpenTelemetry packages

Heavy enterprise dependencies

Incompatible versions for Python 3.13

✅ Fix

Reduced to minimal stable dependency set compatible with Python 3.11.

⚙️ Setup Instructions
✅ Prerequisites

Python 3.11 (Recommended)

Google Gemini API Key

⚠️ Python 3.13 may cause dependency build failures (pandas).

1️⃣ Clone Repository
git clone <repo-url>
cd financial-document-analyzer
2️⃣ Create Virtual Environment
py -3.11 -m venv venv
venv\Scripts\activate   # Windows
3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Create .env File

Create a .env file in root directory:

GOOGLE_API_KEY=your_gemini_api_key_here
5️⃣ Run Application
python -m uvicorn main:app --reload
6️⃣ Open API Docs

Visit:

http://127.0.0.1:8000/docs

Swagger UI will open.

🚀 Usage Instructions
Endpoint: POST /analyze

Upload a financial PDF document.

Form Parameters:
Field	Type	Required	Description
file	File	✅	Financial PDF document
query	String	❌	Custom analysis instruction

Default query:

Analyze this financial document for investment insights
📘 API Documentation
🔹 GET /

Health check endpoint.

Response:
{
  "message": "Financial Document Analyzer API is running"
}
🔹 POST /analyze

Analyzes uploaded financial document.

Request:

multipart/form-data

PDF file upload

Response:
{
  "status": "success",
  "query": "Analyze this financial document",
  "analysis": {
    "revenue": "$22.5B",
    "net_income": "$1.2B",
    "operating_margin": "4.1%",
    "cash_flow": "$2.5B operating cash flow",
    "key_risks": [
      "Revenue declined 12% YoY",
      "Operating income decreased 42%",
      "Macroeconomic uncertainty"
    ]
  },
  "file_processed": "TSLA-Q2-2025-Update.pdf"
}
🧱 Architecture (Minimal Version)
Upload PDF
    ↓
Extract Text (LangChain)
    ↓
CrewAI Agent (Gemini LLM)
    ↓
Structured Financial JSON Output
🛡️ Safety Improvements Implemented

Removed fabricated financial advice

Removed fake URLs

Removed speculative predictions

Reduced hallucination via structured JSON output

Added deterministic financial extraction logic

📌 Design Decisions

Minimal architecture for stability

Single agent for deterministic output

Structured JSON response

Gemini LLM with low temperature (0.2)

Python 3.11 compatibility