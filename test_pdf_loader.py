from src.pdf_loader import extract_text

with open("sample.pdf", "rb") as file:
    pdf_bytes = file.read()

pages = extract_text(pdf_bytes)

print(f"Total pages: {len(pages)}")

for page in pages:
    print(f"\n--- Page {page['page_number']} ---")
    print(page["text"][:500])
