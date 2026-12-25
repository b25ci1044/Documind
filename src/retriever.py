def retrieve_chunks(chunks, scores, indices):

    if not chunks:
        raise ValueError("No document chunks available.")

    if len(scores) != len(indices):
        raise ValueError("Scores and indices have different lengths.")

    results = []

    for score, idx in zip(scores, indices):

        idx = int(idx)

        # Ignore FAISS's missing-result marker
        if idx == -1:
            continue

        if idx < 0 or idx >= len(chunks):
            raise ValueError("Retrieved index is outside chunk boundaries.")

        chunk = chunks[idx]

        results.append({
            "text": chunk["text"],
            "page_number": chunk["page_number"],
            "similarity": float(score)
        })

    return results