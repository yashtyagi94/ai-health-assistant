# 🩺 AI Health Assistant

AI Health Assistant is a full-stack AI-powered healthcare report analysis platform that allows users to upload medical reports in PDF or image format and receive intelligent health insights using OCR and Large Language Models (LLMs).

The project combines:

* ⚛️ React frontend
* 🐍 Django REST Framework backend
* 🔍 OCR using Tesseract
* 🤖 AI-powered medical explanation using Groq LLMs

This project was built to simulate a real-world AI healthcare workflow where unstructured medical reports are converted into structured health insights.

---

# 🚀 Features

## ✅ Upload Medical Reports

Supports:

* PDF reports
* Scanned PDFs
* JPG / PNG medical report images

---

## ✅ OCR-Based Text Extraction

Uses:

* PyMuPDF for PDF parsing
* Tesseract OCR for scanned reports and images

The system intelligently:

* extracts direct text from PDFs
* falls back to OCR when needed

---

## ✅ AI-Powered Metric Extraction

Extracts medical values such as:

* WBC
* Hemoglobin
* Platelets
* Blood Sugar
* and more

Uses a hybrid pipeline:

* Regex extraction
* LLM fallback extraction

---

## ✅ AI Medical Explanation

Generates simplified AI-based explanations of extracted health metrics using Groq + Llama 3.

Example:

* metric interpretation
* possible abnormalities
* simplified health guidance

---

## ✅ Modern Frontend Dashboard

Built using:

* React
* Vite
* Tailwind CSS

Includes:

* modern dark UI
* upload dashboard
* responsive metric cards
* AI explanation panel

---

# 🛠️ Tech Stack

## Frontend

* React
* Vite
* Tailwind CSS
* Axios
* Framer Motion

## Backend

* Django
* Django REST Framework
* django-cors-headers

## AI / OCR

* Tesseract OCR
* PyMuPDF
* Pillow
* Groq API
* Llama 3

---

# 📂 Project Structure

```bash
ai-health-assistant/
│
├── backend/
│   ├── reports/
│   ├── media/
│   ├── backend/
│   └── manage.py
│
└── frontend/
    ├── src/
    │   ├── components/
    │   ├── pages/
    │   ├── services/
    │   └── assets/
```

---

# ⚙️ Installation

## 1️⃣ Clone Repository

```bash
git clone <your-repo-link>
cd ai-health-assistant
```

---

# 🐍 Backend Setup

## Create Virtual Environment

```bash
python -m venv venv
```

Activate:

### Windows

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create `.env` file inside backend:

```env
GROQ_API_KEY=your_api_key_here
```

---

## Run Backend

```bash
python manage.py migrate
python manage.py runserver
```

Backend runs on:

```bash
http://127.0.0.1:8000/
```

---

# ⚛️ Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on:

```bash
http://localhost:5173/
```

---

# 🔍 OCR Setup (Windows)

Install Tesseract OCR:

👉 [https://github.com/UB-Mannheim/tesseract/wiki](https://github.com/UB-Mannheim/tesseract/wiki)

Add path:

```bash
C:\Program Files\Tesseract-OCR\
```

---

# 🧠 AI Pipeline Workflow

```text
PDF / Image Upload
        ↓
Text Extraction
        ↓
OCR Fallback
        ↓
Metric Extraction
        ↓
LLM Fallback
        ↓
Structured JSON
        ↓
AI Medical Explanation
```

---

# 📸 Current UI

Features currently implemented:

* Upload dashboard
* AI metric cards
* AI explanation panel
* Responsive design
* Modern glassmorphism UI

---

# 🔥 Future Improvements

Planned upgrades:

* RAG-based report chatbot
* Vector database integration
* Authentication system
* Report history
* Health score system
* Charts & visualizations
* PDF preview
* Drag & drop upload
* Advanced OCR preprocessing
