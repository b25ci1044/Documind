from src.pdf_loader import extract_text
from src.text_splitter import split_text
from src.embedding import generate_embeddings

with open("sample.pdf", "rb") as file:
    pdf_bytes = file.read()

pages = extract_text(pdf_bytes)
chunks = split_text(pages)
embeddings = generate_embeddings(chunks)

print(f"Total pages: {len(pages)}")
print(f"Total chunks: {len(chunks)}")
print("Embedding shape:", embeddings.shape)

print(embeddings[0])