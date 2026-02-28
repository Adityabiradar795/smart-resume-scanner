from PyPDF2 import PdfReader
import io


def extract_text_from_pdf(file_bytes: bytes) -> str:
    text = ""

    try:
        pdf_stream = io.BytesIO(file_bytes)
        reader = PdfReader(pdf_stream)

        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

    except Exception as e:
        print("PDF parsing error:", e)
        raise e

    return text.lower()