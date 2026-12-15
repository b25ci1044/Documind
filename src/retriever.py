
def retrieve_chunks(chunks, scores, indices):
    results = []

    for score, idx in zip(scores, indices):
        if idx != -1:
            results.append({
                "text": chunks[idx]["text"],
                "page_number": chunks[idx]["page_number"],
                "similarity": float(score)
            })

    return results