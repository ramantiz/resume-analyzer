from openai import OpenAI
import os
from dotenv import load_dotenv

# Загружаем переменные окружения (.env)
load_dotenv()

# Инициализация клиента OpenAI
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("❌ OPENAI_API_KEY not found. Please add it to your .env file.")

client = OpenAI(api_key=api_key)


# === 1️⃣ Анализ резюме ===
async def analyze_resume(text: str):
    """
    Send resume text to GPT for extremely strict, FAANG-level feedback.
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a senior FAANG hiring manager and technical recruiter. "
                        "Evaluate resumes with the same rigor as used for Google or Meta software engineering roles. "
                        "You are strict, detailed, and critical. "
                        "Do not praise weak resumes. Focus on measurable achievements, impact, and technical specificity. "
                        "Identify every flaw, missing metric, vague phrasing, and poor structure. "
                        "Output the result as a JSON object with four sections: "
                        "{structure_feedback, keyword_feedback, style_feedback, improvement_suggestions}. "
                        "For each section, provide clear bullet points with short but precise comments."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Analyze this resume for FAANG-level readiness. Be brutally honest, "
                        f"highlighting weaknesses, missing depth, and vague descriptions. "
                        f"Output only JSON. Resume text:\n{text}"
                    )
                }
            ]
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"⚠️ Error while analyzing resume: {str(e)}"


# === 2️⃣ Переписывание секции ===
async def rewrite_text(section: str):
    """
    Отправляет текст секции в GPT и возвращает улучшенную версию.
    """
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are an expert FAANG-level resume editor."},
                {"role": "user", "content": (
                    "Rewrite the following resume section to be concise, professional, "
                    "and metrics-driven (FAANG style). Maintain meaning.\n\nSection:\n" + section
                )}
            ]
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"⚠️ Error while rewriting section: {str(e)}"