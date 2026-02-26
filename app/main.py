from fastapi import FastAPI, UploadFile, File, Form
import os
import uuid
from worker.celery_worker import process_financial_document
from db.database import engine
from db.models import Base, AnalysisResult
from db.database import SessionLocal

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Financial Document Analyzer")

UPLOAD_DIR = "data"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    query: str = Form(default="Analyze this financial document objectively")
):
    file_id = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{file_id}.pdf")

    with open(file_path, "wb") as f:
        content = await file.read()
        f.write(content)

    task = process_financial_document.delay(file_path, file.filename, query)

    return {
        "status": "processing",
        "task_id": task.id
    }

@app.get("/result/{analysis_id}")
def get_result(analysis_id: str):
    session = SessionLocal()
    result = session.query(AnalysisResult).filter(AnalysisResult.id == analysis_id).first()
    session.close()

    if not result:
        return {"status": "not_found"}

    return {
        "status": "completed",
        "data": result.result
    }