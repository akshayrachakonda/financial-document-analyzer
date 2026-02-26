# task.py

from crewai import Task
from agents import financial_analyst
from tools import FinancialDocumentTool

analyze_financial_document = Task(
    description=(
        "Read the uploaded financial document carefully.\n"
        "Extract key financial metrics including:\n"
        "- Total Revenue\n"
        "- Net Income\n"
        "- Operating Margin\n"
        "- Cash Flow\n"
        "- Major Risks mentioned\n\n"
        "Use only information from the document.\n"
        "Do not fabricate numbers.\n"
        "If data is missing, state 'Not Available'."
    ),
    expected_output=(
        "Return the analysis in JSON format:\n"
        "{\n"
        '  "revenue": "",\n'
        '  "net_income": "",\n'
        '  "operating_margin": "",\n'
        '  "cash_flow": "",\n'
        '  "key_risks": []\n'
        "}"
    ),
    agent=financial_analyst
)