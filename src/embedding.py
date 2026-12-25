from sentence_transformers import SentenceTransformer

# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(chunks):

    if not isinstance(chunks, list) or not chunks:
        raise ValueError("No text provided for embedding generation.")

    texts = []

    for chunk in chunks:

        if not isinstance(chunk, dict):
            raise ValueError("Each chunk must be a dictionary.")

        text = chunk.get("text")

        if not isinstance(text, str) or not text.strip():
            raise ValueError("Every chunk must contain non-empty text.")

        texts.append(text)

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return embeddings