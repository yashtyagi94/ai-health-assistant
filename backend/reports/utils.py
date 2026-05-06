import fitz
import pytesseract
import re
import json
from PIL import Image
import os
from groq import Groq

client = Groq(api_key = os.getenv("GROQ_API_KEY"))
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# def extract_text_from_pdf(file_path):
#     text = ""
#     doc = fitz.open(file_path)
    
#     for page in doc:
#         page_text = page.get_text()
#         if page_text.strip():
#             text += page.get_text()
#         else:
#             pix = page.get_pixmap()
#             img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
#             text += pytesseract.image_to_string(img)
#     return text



def extract_text(file_path):

    text = ""

    ext = os.path.splitext(file_path)[1].lower()

    # PDF SUPPORT
    if ext == ".pdf":

        doc = fitz.open(file_path)

        for page in doc:

            page_text = page.get_text()

            if page_text.strip():

                text += page_text

            # OCR fallback
            else:

                pix = page.get_pixmap()

                img = Image.frombytes(
                    "RGB",
                    [pix.width, pix.height],
                    pix.samples
                )

                text += pytesseract.image_to_string(img)

    # IMAGE SUPPORT
    elif ext in [".png", ".jpg", ".jpeg"]:

        img = Image.open(file_path)

        text = pytesseract.image_to_string(img)

    return text

# def extract_health_metrics(text):
#     patterns = {
#         "Hemoglobin": r"(hemoglobin|hb)[^\d]*(\d+\.?\d*)",
#         "WBC": r"(wbc|leucocyte)[^\d]*(\d+\.?\d*)",
#         "Platelets": r"(platelet)[^\d]*(\d+\.?\d*)",
#         "Glucose": r"(glucose|sugar)[^\d]*(\d+\.?\d*)"
#     }
    
#     extracted = []
    
#     for name, pattern in patterns.items():
#         matches = re.findall(pattern, text.lower())
        
#         for match in matches:
#             # if isinstance(match, tuple):
#             #     value = match[1] if len(match) > 1 else match[0]
#             # else:
#             value = match[1]
            
#             extracted.append({
#                 "name": name,
#                 "value": value
#             })
#     return extracted

def extract_health_metrics(text):
    extracted = []

    text = text.lower().replace('\n', ' ')

    wbc_match = re.search(r"leucocyte\s+count\s+(\d{3,5})", text)
    if wbc_match:
        value = wbc_match.group(1)

        if value != "000":
            extracted.append({
                "name": "WBC",
                "value": value
            })

    hb_match = re.search(r"(hemoglobin|hb)[^\d]*(\d+\.?\d*)", text)
    if hb_match:
        extracted.append({
            "name": "Hemoglobin",
            "value": hb_match.group(2)
        })

    return extracted

def generate_health_explanation(metrics):
    if not metrics:
        return "No valid health metrics could be extracted from this report."

    prompt = f"""
You are a medical assistant.

These are extracted health metrics from a blood report:
{metrics}

Your task:
- Explain each metric simply
- Tell if it's normal or abnormal (use general ranges)
- Give short advice

DO NOT ask questions.
DO NOT play games.
ONLY give medical explanation.
"""

    
    response = client.chat.completions.create(
        model = "llama-3.1-8b-instant",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a professional medical report assistant. "
                    "You ONLY explain blood test results. "
                    "Do not ask questions. "
                    "Do not behave like a chatbot. "
                    "Do not suggest games or prompts. "
                    "Give concise medical explanations only."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    
    return response.choices[0].message.content
    
    
def extract_metrics_with_llm(text):
    prompt = f"""
You are a medical data extractor.

From this lab report text:
{text}



Extract health metrics in JSON format like:
[
  {{ "name": "Hemoglobin", "value": "13.5", "unit": "g/dL" }},
  {{ "name": "WBC", "value": "8000" }}
]

Rules:
- Only extract real numeric values (ignore 000 or invalid)
- Fix OCR errors if possible
- Return ONLY valid JSON.
- NO explanation.
- NO markdown.
- NO code block.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

def parse_llm_json(response_text):
    try:
        json_match = re.search(r"\[.*\]", response_text, re.DOTALL)
        
        if json_match:
            json_str = json_match.group(0)
            return json.loads(json_str)
        
        return []
    
    except Exception as e:
        print("JSON parse error:", e)
        return []
    
def clean_metrics(metrics):

    cleaned = []

    for metric in metrics:

        value = str(metric.get("value", "")).strip()

        if not value or value.lower() == "null":
            continue

        if value in ["0", "0.0", "000"]:
            continue

        cleaned.append(metric)

    return cleaned