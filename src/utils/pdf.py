from __future__ import annotations
from pathlib import Path
from typing import Optional
from pypdf import PdfReader

def extract_text_from_pdf(path: str | Path, max_chars: Optional[int] = 120_000) -> str:
    """Extracts text from a PDF. Trims to max_chars to keep LLM prompt sane."""
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"PDF not found: {p}")
    reader = PdfReader(str(p))
    chunks = []
    for page in reader.pages:
        txt = page.extract_text() or ""
        chunks.append(txt)
        if max_chars and sum(len(c) for c in chunks) >= max_chars:
            break
    text = "\n\n".join(chunks)
    if max_chars and len(text) > max_chars:
        text = text[:max_chars]
    return text.strip()
