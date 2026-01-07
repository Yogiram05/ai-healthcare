import PyPDF2

def extract_text_from_pdf(pdf_path):
    # Using PyPDF2 for simpler text extraction (no Poppler needed)
    full_text = ""
    
    with open(pdf_path, 'rb') as file:
        pdf_reader = PyPDF2.PdfReader(file)
        for page in pdf_reader.pages:
            text = page.extract_text()
            full_text += text + "\n"
    
    return full_text
