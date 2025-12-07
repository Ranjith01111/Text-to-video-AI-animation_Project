import os
from pypdf import PdfReader

def extract_text_from_pdf(pdf_path):
    """Extracts text from a PDF file."""
    try:
        reader = PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return None

def clean_text(text):
    """Basic text cleaning."""
    # Remove excessive whitespace
    text = " ".join(text.split())
    return text

def chunk_text(text, chunk_size=1000):
    """Splits text into manageable chunks for the LLM."""
    # Simple character-based chunking for now. 
    # In a real app, semantic chunking is better.
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])
    return chunks
