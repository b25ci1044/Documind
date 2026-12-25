# 📚 DocuMind

Upload a PDF and ask questions about it in plain language. DocuMind is a Retrieval-Augmented Generation (RAG) app: it finds the passages most relevant to your question, gives them to a language model, and shows which pages were retrieved.

## Features

- **PDF question answering** through a simple Streamlit interface
- **Semantic search** using Sentence Transformers and FAISS, run on your machine
- **Page references** listed under every answer
- **Model fallback:** uses Google Gemini first, and a local Qwen model if Gemini is unavailable
- **Session chat history**, cleared when you change or remove the document
- **Prompt-injection guard:** the prompt tells the model to treat document text as data, not instructions

## How it works

```mermaid
flowchart LR
    A[PDF upload] --> B[Extract text<br/>PyMuPDF]
    B --> C[Split into chunks]
    C --> D[Embed chunks<br/>all-MiniLM-L6-v2]
    D --> E[(FAISS index)]
    Q[Your question] --> F[Embed question]
    F --> E
    E --> G[Top 3 chunks]
    G --> H[Gemini<br/>or local Qwen]
    H --> I[Answer + pages]
```

1. Text is extracted from the PDF page by page.
2. Each page is split into 500-character chunks that overlap by 100 characters.
3. Chunks are turned into normalized embeddings and stored in a FAISS inner-product index (equivalent to cosine similarity).
4. Your question is embedded the same way, and the 3 closest chunks are retrieved.
5. The model answers using those chunks as its main reference, adding general knowledge where useful.

## Tech stack

| Part | Tool |
|---|---|
| Interface | Streamlit |
| PDF parsing | PyMuPDF |
| Embeddings | Sentence Transformers (`all-MiniLM-L6-v2`) |
| Vector search | FAISS |
| Primary model | Google Gemini (`gemini-3.8-flash`) |
| Fallback model | Qwen3 4B Instruct via LM Studio |

## Getting started

### Prerequisites

- Python 3.12
- A [Gemini API key](https://aistudio.google.com/apikey), or [LM Studio](https://lmstudio.ai) for local use (both if you want the fallback)

### Installation

```bash
git clone https://github.com/b25ci1044/Documind.git
cd Documind
python -m venv venv
```

Activate the virtual environment:

```bash
# Windows (PowerShell)
venv\Scripts\Activate.ps1

# macOS / Linux
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### Configuration

Create a file named `.env` in the project root:

```
GEMINI_API_KEY=your_api_key_here
```

`.env` is listed in `.gitignore`. Never commit your API key.

### Local fallback (optional)

1. In LM Studio, download a Qwen3 4B Instruct model.
2. Load it and start the local server at `http://127.0.0.1:1234`.
3. Make sure the model identifier is `qwen3-4b-instruct-2507`, or change it in `src/llm.py`.

### Run

```bash
streamlit run app.py
```

Open the address shown in the terminal (usually `http://localhost:8501`). The first run downloads the embedding model, so it needs an internet connection and takes longer.

## Usage

1. Upload a PDF.
2. Wait for the "Document processed successfully!" message.
3. Type a question and click **Ask DocuMind**.

## Project structure

```
Documind/
├── app.py                 # Streamlit interface
├── requirements.txt
└── src/
    ├── pdf_loader.py      # Text extraction
    ├── text_splitter.py   # Chunking with overlap
    ├── embedding.py       # Embedding generation
    ├── vector_store.py    # FAISS index and search
    ├── retriever.py       # Maps search results to chunks
    ├── llm.py             # Gemini and Qwen calls
    └── rag_pipeline.py    # Connects the steps and builds the prompt
```

## Privacy

Embeddings and search run locally. When Gemini is used, your question and the retrieved passages are sent to Google. To keep them on your machine, leave `GEMINI_API_KEY` unset (and remove it from your system environment) and use LM Studio.

## Limitations

- Scanned or image-only PDFs are not supported (no OCR).
- Answers may include the model's general knowledge, and this is not marked. Check important facts against the document.
- Listed pages are the ones retrieved, even if the answer did not rely on them.
- Each question is answered on its own; earlier chat messages are not sent to the model.
- Only 3 chunks are retrieved per question, so whole-document summaries may be incomplete.
- One PDF at a time, and nothing is saved after the session ends.

## Possible improvements

- OCR for scanned documents
- Follow-up questions that use chat history
- Support for multiple documents
- Automated tests
