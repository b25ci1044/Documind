import faiss
import numpy as np

def create_index(embeddings):
    embeddings=np.asarray(embeddings, dtype=np.float32)

    dimension=embeddings.shape[1]

    #Similarity search index
    index=faiss.IndexFlatIP(dimension)

    #Storing embeddings in the index
    index.add(embeddings)

    return index

def search_index(index, query_embedding, top_k=3):
    query_embedding=np.asarray([query_embedding], dtype=np.float32)

    scores, indices=index.search(query_embedding, top_k)

    return scores[0], indices[0]