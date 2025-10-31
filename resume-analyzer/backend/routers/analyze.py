from fastapi import APIRouter, UploadFile, File
from services.ocr_service import extract_text
from services.openai_service import analyze_resume

router = APIRouter()

@router.post("/")
async def analyze_resume_file(file: UploadFile = File(...)):
    text = await extract_text(file)
    feedback = await analyze_resume(text)
    return {"text": text, "feedback": feedback}