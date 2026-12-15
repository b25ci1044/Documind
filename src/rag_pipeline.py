
from src.pdf_loader import extract_text
from src.text_splitter import split_text
from src.embedding import generate_embeddings
from src.vector_store import create_index, search_index
from src.retriever import retrieve_chunks
from src.llm import generate_answer


def run_rag(pdf_bytes, query, top_k=3):

    # 1. Extract text from PDF
    pages = extract_text(pdf_bytes)

    # 2. Split extracted text into chunks
    chunks = split_text(pages)

    # 3. Generate embeddings for document chunks
    embeddings = generate_embeddings(chunks)

    # 4. Create FAISS index
    index = create_index(embeddings)

    # 5. Generate embedding for user query
    query_embedding = generate_embeddings([
        {"text": query}
    ])

    # 6. Search for relevant chunks
    scores, indices = search_index(
        index,
        query_embedding[0],
        top_k
    )

    # 7. Retrieve relevant text
    results = retrieve_chunks(chunks, scores, indices)

    # 8. Prepare context for the LLM
    context = "\n\n".join(
        result["text"] for result in results
    )

    prompt = f"""
    Answer the user's question using the provided document context.

    If the answer is not available in the context,
    clearly say that the document does not provide the answer.

    Document Context:
    {context}

    User Question:
    {query}
    """

    # 9. Generate final answer
    answer = generate_answer(prompt)

    return answer