from pypdf import PdfReader
from pathlib import Path
from typing import BinaryIO


def extract_text_from_pdf(pdf_file: str | Path | BinaryIO) -> str:
    """从PDF中提取所有可读文本。"""
    reader = PdfReader(pdf_file)
    page_texts: list[str] = []

    for page_number, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        text = text.strip()
        if text:
            page_texts.append(f"--- Page {page_number} ---\n{text}")

    return "\n\n".join(page_texts) #每一页文本两行间隔
