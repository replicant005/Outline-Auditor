import pdfplumber
from pathlib import Path
from datetime import datetime
from docx import Document
from bs4 import BeautifulSoup


def parse_pdf(file_path: str) -> dict:
    # we are storing text, page by page
    text_blocks = []

    with pdfplumber.open(file_path) as pdf:
        # extract text from each page and keep a count of each page
        for page_number, page in enumerate(pdf.pages, start=1):
            page_text = page.extract_text()

            # if there is no text content, skip the current iteration and move to the next one
            if not page_text:
                continue

            # iterate through the lines as well to keep what content is from which line and page
            for line_index, line in enumerate(page_text.splitlines()):
                # remove white spaces from the line
                clean_line = line.strip()

                if clean_line:
                    text_blocks.append({
                        # add in the clean line to the text block array that will be returned,
                        # which includes the lines extracted from doc and the additional data
                        # which specifies file type for that line, page number and the line index
                        "text": clean_line,
                        "source": {
                            "file_type": "pdf",
                            "page": page_number,
                            "block_index": line_index
                        }
                    })

    raw_text = "\n".join(block["text"] for block in text_blocks)

    return {
        "blocks": text_blocks,
        "raw_text": raw_text,
        "metadata": {
            "source_type": "pdf",
            "file_name": Path(file_path).name,
            "page_count": max((b["source"]["page"] for b in text_blocks), default=0),
            "extracted_at": datetime.utcnow().isoformat()
        }
    }


def parse_docx(file_path: str) -> dict:
    # DOCX does not have pages in a strict sense, so we simulate page = 1
    text_blocks = []

    doc = Document(file_path)

    for para_index, para in enumerate(doc.paragraphs):
        clean_text = para.text.strip()

        if clean_text:
            text_blocks.append({
                "text": clean_text,
                "source": {
                    "file_type": "docx",
                    "page": 1,
                    "block_index": para_index
                }
            })

    raw_text = "\n".join(block["text"] for block in text_blocks)

    return {
        "blocks": text_blocks,
        "raw_text": raw_text,
        "metadata": {
            "source_type": "docx",
            "file_name": Path(file_path).name,
            "page_count": 1 if text_blocks else 0,
            "extracted_at": datetime.utcnow().isoformat()
        }
    }


def parse_html(file_path: str) -> dict:
    # HTML parsing focuses on visible text content only
    text_blocks = []

    with open(file_path, encoding="utf-8") as f:
        soup = BeautifulSoup(f, "html.parser")

    # remove script and style tags
    for tag in soup(["script", "style"]):
        tag.decompose()

    lines = soup.get_text(separator="\n").splitlines()

    for line_index, line in enumerate(lines):
        clean_text = line.strip()

        if clean_text:
            text_blocks.append({
                "text": clean_text,
                "source": {
                    "file_type": "html",
                    "page": 1,
                    "block_index": line_index
                }
            })

    raw_text = "\n".join(block["text"] for block in text_blocks)

    return {
        "blocks": text_blocks,
        "raw_text": raw_text,
        "metadata": {
            "source_type": "html",
            "file_name": Path(file_path).name,
            "page_count": 1 if text_blocks else 0,
            "extracted_at": datetime.utcnow().isoformat()
        }
    }


def load_outline(file_path: str) -> dict:
    # entry point that routes based on file type
    ext = file_path.lower()

    if ext.endswith(".pdf"):
        return parse_pdf(file_path)

    if ext.endswith(".docx"):
        return parse_docx(file_path)

    if ext.endswith(".html") or ext.endswith(".htm"):
        return parse_html(file_path)

    raise ValueError("Unsupported file type")
