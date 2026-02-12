# Resume Optimiser (MVP – In Progress)

Resume Optimiser is an AI-powered resume analysis tool designed to evaluate resumes against job descriptions. The goal of this MVP is to build a clean backend pipeline that ingests PDF resumes, extracts text, and prepares the document for structured analysis. This project is being built incrementally with a focus on backend fundamentals and system design clarity.

## Week 1 – Backend Foundations

✔ FastAPI server setup  
✔ PDF upload endpoint (multipart handling)  
✔ MIME type validation  
✔ PDF text extraction using pypdf  
✔ Basic error handling for corrupted PDFs  

## Architecture (Current)

Client → FastAPI Backend → PDF Extraction Pipeline

1. Client uploads resume (POST /upload)
2. FastAPI validates MIME type
3. pypdf extracts machine-readable text
4. Text preview returned in response

## Setup & Run

1. Clone the repository
2. Create virtual environment:
   python -m venv .venv
3. Activate:
   .venv\Scripts\activate
4. Install dependencies:
   python -m pip install -r requirements.txt
5. Start server:
   uvicorn server:app --reload
6. Visit:
   http://127.0.0.1:8000/docs

## Current Limitations

- Scanned PDFs (image-based resumes) are not supported (OCR required)
- No resume section parsing yet
- No AI analysis yet
- No persistent storage

## Next Milestones

- Resume text normalization
- Section segmentation (Skills, Experience, Education)
- AI-based resume evaluation
- Job description matching
- Results scoring system
