"""Downloads the Essential Philips PDFs, extracts their text and saves it as chunks.

Run it from the project root:  python -m scripts.process_pdfs

If a download is blocked on your network, save that PDF by hand in data/pdfs/
as <ID>.pdf (for example DOC-01.pdf) and run the script again.
"""
import csv
import json

import requests
from pypdf import PdfReader

from app.config.constants import (
    CHUNK_SIZE,
    CHUNKS_PATH,
    PDF_DIR,
    PDF_LINKS_CSV_PATH,
    PDF_PRIORITY_TO_USE,
)

# Some sites reject requests that do not look like a browser
BROWSER_HEADERS = {"User-Agent": "Mozilla/5.0"}


def read_documents() -> list[dict]:
    """Read the links file and keep only the documents we need."""
    documents = []
    with open(PDF_LINKS_CSV_PATH, newline="", encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            if row["Priority"].strip() == PDF_PRIORITY_TO_USE:
                documents.append(
                    {
                        "id": row["ID"].strip(),
                        "title": row["Document title"].strip(),
                        "url": row["Official Philips PDF URL"].strip(),
                    }
                )
    return documents


def download_pdf(document: dict) -> bool:
    """Download one PDF. Returns True if the file is there afterwards."""
    pdf_path = PDF_DIR / f"{document['id']}.pdf"
    if pdf_path.exists():
        print(f"{document['id']}: already downloaded, skipping")
        return True

    try:
        response = requests.get(document["url"], headers=BROWSER_HEADERS, timeout=60)
        response.raise_for_status()
    except requests.RequestException as error:
        print(f"{document['id']}: download failed ({error})")
        print(f"   Save the PDF by hand as {pdf_path} and run this script again.")
        return False

    pdf_path.write_bytes(response.content)
    print(f"{document['id']}: downloaded")
    return True


def make_chunks(document: dict) -> list[dict]:
    """Read the PDF page by page and cut each page's text into small chunks."""
    pdf_path = PDF_DIR / f"{document['id']}.pdf"
    chunks = []
    try:
        reader = PdfReader(pdf_path)
        pages = [page.extract_text() or "" for page in reader.pages]
    except Exception as error:  # pylint: disable=broad-except
        print(f"{document['id']}: could not read the PDF ({error})")
        return chunks

    for page_number, page_text in enumerate(pages, start=1):
        text = " ".join(page_text.split())  # removes extra spaces and line breaks
        for start in range(0, len(text), CHUNK_SIZE):
            piece = text[start:start + CHUNK_SIZE]
            chunks.append(
                {
                    "chunk_id": f"{document['id']}-p{page_number}-{start // CHUNK_SIZE + 1}",
                    "document_title": document["title"],
                    "page": page_number,
                    "text": piece,
                }
            )
    print(f"{document['id']}: {len(pages)} pages, {len(chunks)} chunks")
    return chunks


def main() -> None:
    """Download, extract and save."""
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    CHUNKS_PATH.parent.mkdir(parents=True, exist_ok=True)

    all_chunks = []
    for document in read_documents():
        if download_pdf(document):
            all_chunks.extend(make_chunks(document))

    if not all_chunks:
        print("No chunks were made, so chunks.json was not written.")
        return

    with open(CHUNKS_PATH, "w", encoding="utf-8") as file:
        json.dump(all_chunks, file, ensure_ascii=False)
    print(f"Saved {len(all_chunks)} chunks to {CHUNKS_PATH}")


if __name__ == "__main__":
    main()