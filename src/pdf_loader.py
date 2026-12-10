
import pymupdf  # PyMuPDF


def extract_text(pdf_bytes):
    """
    Extract text from a PDF page by page.

    Args:
        pdf_bytes: PDF content in bytes.

    Returns:
        A list of dictionaries containing page numbers and text.
    """

    try:
        document = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        pages = []

        for page_number, page in enumerate(document, start=1):
            text = page.get_text("text")

            pages.append({
                "page_number": page_number,
                "text": text
            })

        document.close()

        return pages

    except Exception as e:
        raise ValueError(f"Could not process PDF: {e}")
