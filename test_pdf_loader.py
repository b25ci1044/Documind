from src.pdf_loader import extract_text
from src.text_splitter import split_text
from src.embedding import generate_embeddings
from src.vector_store import create_index, search_index

with open("sample.pdf", "rb") as file:
    pdf_bytes = file.read()

pages = extract_text(pdf_bytes)
chunks = split_text(pages)
embeddings = generate_embeddings(chunks)

index=create_index(embeddings)

#using first chunk as a sample query
query=chunks[0]["text"]
query_embedding=generate_embeddings([{"text": query}])

scores, indices = search_index(index, query_embedding[0])

print("Total chunks:", len(chunks))
print("\nSearch results:")

for score, idx in zip(scores, indices):
    if idx != -1:
        print(f"\nSimilarity: {score:.4f}")
        print(f"Page: {chunks[idx]['page_number']}")
        print(chunks[idx]["text"])