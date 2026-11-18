import os
import tempfile
from typing import List

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from anonymize import anonymize
from extractor import extract_text
from gaps import roadmap
from matcher import match

app = FastAPI(title="AI Resume Screener")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

MAX_BATCH = 20


async def read_resume(upload: UploadFile) -> str:
    """Save the upload temporarily, extract its text, and anonymize it."""
    name = upload.filename or "resume"
    suffix = os.path.splitext(name)[1].lower()
    if suffix not in (".pdf", ".docx"):
        raise HTTPException(status_code=400, detail=f"{name}: upload a PDF or DOCX file.")

    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(await upload.read())
        path = tmp.name
    try:
        text = extract_text(path)
    finally:
        os.remove(path)

    if not text:
        raise HTTPException(
            status_code=422,
            detail=f"{name}: no text found. The file may be a scanned image.",
        )
    return anonymize(text)


@app.get("/")
def health():
    return {"status": "ok"}


@app.post("/analyze")
async def analyze(resume: UploadFile = File(...), jd_text: str = Form(...)):
    if not jd_text.strip():
        raise HTTPException(status_code=400, detail="Job description is empty.")
    text = await read_resume(resume)
    result = match(text, jd_text)
    result["roadmap"] = roadmap(result["missing_required"], result["missing_nice"])
    result["anonymized"] = True
    return result


@app.post("/rank")
async def rank(resumes: List[UploadFile] = File(...), jd_text: str = Form(...)):
    if not jd_text.strip():
        raise HTTPException(status_code=400, detail="Job description is empty.")
    if len(resumes) > MAX_BATCH:
        raise HTTPException(status_code=400, detail=f"Upload at most {MAX_BATCH} resumes at a time.")

    candidates, errors, warning = [], [], ""
    for upload in resumes:
        try:
            text = await read_resume(upload)
        except HTTPException as e:
            errors.append(e.detail)
            continue
        r = match(text, jd_text)
        warning = r["warning"]
        candidates.append({
            "file": upload.filename,
            "score": r["score"],
            "skill_score": r["skill_score"],
            "semantic_score": r["semantic_score"],
            "matched": r["matched_required"] + r["matched_nice"],
            "missing_required": r["missing_required"],
            "missing_nice": r["missing_nice"],
        })
    candidates.sort(key=lambda c: c["score"], reverse=True)
    return {"candidates": candidates, "errors": errors, "warning": warning}