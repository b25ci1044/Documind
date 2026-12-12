from src.pdf_loader import extract_text
from src.text_splitter import split_text

with open("sample.pdf", "rb") as file:
    pdf_bytes = file.read()

pages = extract_text(pdf_bytes)
chunks = split_text(pages)

print(f"Total pages: {len(pages)}")
print(f"Total chunks: {len(chunks)}")

for i, chunk in enumerate(chunks[:5], start=1):
    print(f"\n--- Chunk {i} ---")
    print(f"Page: {chunk['page_number']}")
    print(chunk["text"])