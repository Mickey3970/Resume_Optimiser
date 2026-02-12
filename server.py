from fastapi import FastAPI, File, UploadFile, HTTPException
from pypdf import PdfReader

app = FastAPI()

''' 
TODO: 
1.Validate PDF
2.Pass file.file to PdfReader
3.Iterate over pages
4.Extract text per page
5.Concatenate into a single string
6.Print first 500 characters for inspection
7.Return small preview in response

'''

@app.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    # 1. Basic presence check
    if not file:
        raise HTTPException(
            status_code=400,
            detail="No file uploaded"
        )

    # 2. Minimal validation
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )
    # 3. Extract text from PDF
    try:
        file.file.seek(0)  # Ensure we're at the start of the file
        reader = PdfReader(file.file)
        text = ""

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

        preview = text[:500]

        print("Extracted Preview:\n", preview)

    except Exception:
        raise HTTPException(
            status_code=400, 
            detail="Invalid or corrupted PDF"
        )
    # 4. Dummy success response 
    return {
        "message": "File received and processed successfully",
        "filename": file.filename,
        "content_type": file.content_type,
        "preview": preview
    }

    
