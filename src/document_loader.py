from pathlib import Path

from docx import Document
from pypdf import PdfReader


SUPPORTED_EXTENSIONS = {".txt", ".md", ".docx", ".pdf"}


def load_documents(data_dir: Path) -> list[dict]:
    documents = []

    for path in sorted(data_dir.rglob("*")):
        if not path.is_file() or path.name.startswith("."):
            continue

        extension = path.suffix.lower()
        if extension not in SUPPORTED_EXTENSIONS:
            continue

        text = _read_file(path, extension).strip()
        if text:
            documents.append(
                {
                    "text": text,
                    "metadata": {
                        "file_name": path.name,
                        "file_path": str(path),
                    },
                }
            )

    return documents


def split_into_chunks(text: str, chunk_size: int = 900, overlap: int = 150) -> list[str]:
    clean_text = " ".join(text.split())
    if not clean_text:
        return []

    chunks = []
    start = 0

    while start < len(clean_text):
        end = start + chunk_size
        chunks.append(clean_text[start:end])
        start = end - overlap

        if start < 0:
            start = 0
        if start >= len(clean_text):
            break

    return chunks


def _read_file(path: Path, extension: str) -> str:
    if extension in {".txt", ".md"}:
        return path.read_text(encoding="utf-8", errors="ignore")

    if extension == ".docx":
        document = Document(path)
        return "\n".join(paragraph.text for paragraph in document.paragraphs)

    if extension == ".pdf":
        reader = PdfReader(str(path))
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages)

    return ""

