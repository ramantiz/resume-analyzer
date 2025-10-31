import pytesseract
from PIL import Image
import pdfplumber
import tempfile

async def extract_text(file):
    """Extracts text from image or PDF"""
    suffix = file.filename.split(".")[-1].lower()

    if suffix in ["png", "jpg", "jpeg"]:
        img = Image.open(file.file)
        text = pytesseract.image_to_string(img)
        return text.strip()

    elif suffix == "pdf":
        text = ""
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(await file.read())
            tmp.flush()
            with pdfplumber.open(tmp.name) as pdf:
                for page in pdf.pages:
                    text += page.extract_text() or ""
        return text.strip()

    else:
        raise ValueError("Unsupported file type")