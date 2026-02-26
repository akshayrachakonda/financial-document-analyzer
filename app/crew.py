from crewai import Crew, Process
from app.agents import financial_analyst, risk_assessor
from app.tasks import analysis_task, risk_task

def create_financial_crew():
    return Crew(
        agents=[financial_analyst, risk_assessor],
        tasks=[analysis_task, risk_task],
        process=Process.sequential,
    )