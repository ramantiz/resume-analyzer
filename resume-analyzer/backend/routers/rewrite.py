from fastapi import APIRouter, Body
from services.openai_service import rewrite_text

router = APIRouter()

@router.post("/")
async def rewrite_section(data: dict = Body(...)):
    section = data.get("section", "")
    feedback = await rewrite_text(section)
    return {"rewritten": feedback}