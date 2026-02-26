from crewai import Task
from app.agents import financial_analyst, risk_assessor

analysis_task = Task(
    description="""
    Analyze the uploaded financial document.

    Extract:
    - Company name
    - Reporting quarter
    - Total revenue
    - Net income
    - Operating margin
    - YoY revenue change
    - Cash position

    Return output strictly in JSON format.
    """,
    expected_output="""
    {
      "company": "",
      "quarter": "",
      "revenue": "",
      "net_income": "",
      "operating_margin": "",
      "yoy_change": "",
      "cash_position": ""
    }
    """,
    agent=financial_analyst,
)

risk_task = Task(
    description="""
    Based on the financial analysis,
    identify key financial and macroeconomic risks.
    Provide structured bullet points.
    """,
    expected_output="""
    {
      "risks": []
    }
    """,
    agent=risk_assessor,
)