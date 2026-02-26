from celery import Celery
from app.crew import create_financial_crew
from services.pdf_service import extract_pdf_text
from db.database import SessionLocal
from db.models import AnalysisResult
import json

celery = Celery(
    "financial_tasks",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0",
)

@celery.task
def process_financial_document(file_path: str, filename: str, query: str):
    session = SessionLocal()

    try:
        text = extract_pdf_text(file_path)

        crew = create_financial_crew()
        result = crew.kickoff({"query": query, "document": text})

        db_entry = AnalysisResult(
            filename=filename,
            query=query,
            result=json.dumps(result),
        )

        session.add(db_entry)
        session.commit()

        return {"status": "completed", "id": db_entry.id}

    except Exception as e:
        return {"status": "failed", "error": str(e)}

    finally:
        session.close()