import PyPDF2

def parse_text_file(uploaded_file) -> str:
    """Reads a .txt file and returns the text."""
    return uploaded_file.getvalue().decode("utf-8")

def parse_pdf_file(uploaded_file) -> str:
    """Reads a .pdf file and extracts all text."""
    reader = PyPDF2.PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text

def parse_file(uploaded_file) -> str:
    """Determine file type and extract text."""
    if uploaded_file.name.endswith(".pdf"):
        return parse_pdf_file(uploaded_file)
    elif uploaded_file.name.endswith(".txt"):
        return parse_text_file(uploaded_file)
    else:
        raise ValueError("Unsupported file format. Please upload a .txt or .pdf file.")
