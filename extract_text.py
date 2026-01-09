import pdfplumber
import pytesseract
from PIL import Image

import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"D:\Shreya\tesseract.exe"

def extract_text_from_pdf(pdf_path):
    full_text = ""

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()

            if text:
                full_text += text
            else:
                image = page.to_image(resolution=300).original
                ocr_text = pytesseract.image_to_string(image)
                full_text += ocr_text

    return full_text
