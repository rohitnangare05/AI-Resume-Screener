import pdfplumber
from docx import Document


def extract_text(file_path: str) -> str:
    """Return plain text from a PDF or DOCX resume."""
    path = file_path.lower()

    if path.endswith(".pdf"):
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += (page.extract_text() or "") + "\n"
        return text.strip()

    if path.endswith(".docx"):
        doc = Document(file_path)
        return "\n".join(p.text for p in doc.paragraphs).strip()

    raise ValueError("Unsupported file type. Use PDF or DOCX.")


if __name__ == "__main__":
    import sys
    print(extract_text(sys.argv[1]))