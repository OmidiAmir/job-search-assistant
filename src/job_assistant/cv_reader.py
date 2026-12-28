"""Read a CV file (PDF or Word) and return its text."""

from pathlib import Path

from docx import Document
from docx.table import Table
from pypdf import PdfReader


def read_pdf(path):
    reader = PdfReader(path)
    return "\n".join(page.extract_text() for page in reader.pages)


def read_docx(path):
    lines = []
    for block in Document(path).iter_inner_content():
        if isinstance(block, Table):
            for row in block.rows:
                lines.append(" | ".join(cell.text for cell in row.cells))
        else:
            lines.append(block.text)
    return "\n".join(lines)


def read_cv(path):
    path = Path(path)
    if not path.exists():
        raise ValueError(f"File not found: {path}")

    extension = path.suffix.lower()
    if extension == ".pdf":
        text = read_pdf(path)
    elif extension == ".docx":
        text = read_docx(path)
    else:
        raise ValueError(f"Unsupported file type: {extension}. Use .pdf or .docx.")

    if not text.strip():
        raise ValueError("No text found. The file may be a scanned image.")
    return text