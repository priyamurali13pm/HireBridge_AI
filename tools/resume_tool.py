import fitz  # PyMuPDF

# Extracts text content from uploaded PDF resumes
def extract_resume_text(file_path):
    """
    Extract text from a PDF resume.
    """

    text = ""

    with fitz.open(file_path) as pdf:
        page_count = len(pdf)
        for page in pdf:
            text += page.get_text()

    return {
        "status": "success",
        "text": text,
        "pages": page_count
    }