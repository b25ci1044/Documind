import pymupdf


def extract_text(pdf_bytes):

    # Check for empty input
    if not pdf_bytes:
        raise ValueError("The uploaded PDF is empty.")

    document = None

    try:
        document = pymupdf.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        # Check whether the PDF contains pages
        if len(document) == 0:
            raise ValueError("The PDF contains no pages.")

        pages = []

        for page_number, page in enumerate(document, start=1):

            text = page.get_text("text")

            pages.append({
                "page_number": page_number,
                "text": text
            })

        # Check whether any readable text was extracted
        if not any(page["text"].strip() for page in pages):
            raise ValueError(
                "No readable text found. "
                "The PDF may contain only scanned images."
            )

        return pages

    except ValueError:
        raise

    except Exception as e:
        raise ValueError(f"Could not process PDF: {e}")

    finally:
        if document is not None:
            document.close()