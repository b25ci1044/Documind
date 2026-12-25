import faiss
import numpy as np


def create_index(embeddings):

    embeddings = np.asarray(
        embeddings,
        dtype=np.float32
    )

    # Validate embedding dimensions
    if embeddings.ndim != 2:
        raise ValueError("Embeddings must be a 2D array.")

    if embeddings.shape[0] == 0 or embeddings.shape[1] == 0:
        raise ValueError("Embeddings cannot be empty.")

    if not np.isfinite(embeddings).all():
        raise ValueError("Embeddings contain invalid numerical values.")

    dimension = embeddings.shape[1]

    # Create similarity search index
    index = faiss.IndexFlatIP(dimension)

    # Store embeddings
    index.add(embeddings)

    return index


def search_index(index, query_embedding, top_k=3):

    if index is None:
        raise ValueError("FAISS index is not available.")

    if index.ntotal == 0:
        raise ValueError("FAISS index is empty.")

    if not isinstance(top_k, int) or isinstance(top_k, bool):
        raise ValueError("top_k must be an integer.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    query_embedding = np.asarray(
        query_embedding,
        dtype=np.float32
    ).reshape(1, -1)

    if query_embedding.shape[1] != index.d:
        raise ValueError("Query embedding dimension does not match index.")

    if not np.isfinite(query_embedding).all():
        raise ValueError("Query embedding contains invalid values.")

    # Avoid requesting more results than the index contains
    top_k = min(top_k, index.ntotal)

    scores, indices = index.search(
        query_embedding,
        top_k
    )

    return scores[0], indices[0]