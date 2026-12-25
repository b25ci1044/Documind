def split_text(pages, chunk_size=500, overlap=100):

    # Validate chunk size
    if not isinstance(chunk_size, int) or isinstance(chunk_size, bool):
        raise ValueError("Chunk size must be an integer.")

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    # Validate overlap
    if not isinstance(overlap, int) or isinstance(overlap, bool):
        raise ValueError("Overlap must be an integer.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk size."
        )

    if not isinstance(pages, list):
        raise ValueError("Pages must be provided as a list.")

    chunks = []

    for page in pages:

        if not isinstance(page, dict):
            raise ValueError("Each page must be a dictionary.")

        if "text" not in page or "page_number" not in page:
            raise ValueError("Page data is missing required fields.")

        text = page["text"]
        page_number = page["page_number"]

        if not isinstance(text, str):
            raise ValueError("Page text must be a string.")

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk_text = text[start:end]

            if chunk_text.strip():

                chunks.append({
                    "text": chunk_text,
                    "page_number": page_number
                })

            start += chunk_size - overlap

    return chunks