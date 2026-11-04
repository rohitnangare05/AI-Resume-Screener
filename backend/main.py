import os
import tempfile

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from extractor import extract_text
from gaps import roadmap
from matcher import match

app = FastAPI(title="AI Resume Screener")

# lets the React app (running on port 5173) call this API later
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/analyze")
async def analyze(resume: UploadFile = File(...), jd_text: str = Form(...)):
    suffix = os.path.splitext(resume.filename or "")[1].lower()
    if suffix not in (".pdf", ".docx"):
        raise HTTPException(status_code=400, detail="Upload a PDF or DOCX file.")
    if not jd_text.strip():
        raise HTTPException(status_code=400, detail="Job description is empty.")

    # save the upload to a temporary file so extract_text can read it
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(await resume.read())
        path = tmp.name
    try:
        text = extract_text(path)
    finally:
        os.remove(path)

    if not text:
        raise HTTPException(
            status_code=422,
            detail="No text found. The file may be a scanned image.",
        )

    result = match(text, jd_text)
    result["roadmap"] = roadmap(result["missing_required"], result["missing_nice"])
    return result