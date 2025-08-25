from __future__ import annotations
from PIL import Image
import fitz  # PyMuPDF
import pytesseract

def extract_text_with_ocr(path: str, dpi: int = 200) -> str:
    """
    Extract text from a PDF using the text layer when available.
    If a page has no text, render it to an image and run Tesseract OCR.
    """
    doc = fitz.open(path)
    chunks = []
    for page in doc:
        txt = page.get_text()
        if txt and txt.strip():
            chunks.append(txt)
        else:
            pix = page.get_pixmap(dpi=dpi)
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            chunks.append(pytesseract.image_to_string(img))
    doc.close()
    return "\n".join(chunks)
