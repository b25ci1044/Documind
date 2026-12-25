
import hashlib
import streamlit as st

from src.rag_pipeline import prepare_document, answer_question


st.set_page_config(
    page_title="DocuMind",
    page_icon="📚",
    layout="centered"
)


# Initialize session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []


def clear_document_state():
    """Clear the currently loaded document and its chat history."""

    st.session_state.pop("chunks", None)
    st.session_state.pop("index", None)
    st.session_state.pop("file_hash", None)

    st.session_state.chat_history = []
    st.session_state.pop("question_input", None)


# Application title
st.title("📚 DocuMind")
st.write("Upload a PDF and ask questions about its contents.")


# PDF uploader
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)


if uploaded_file is None:

    # Clear old document if uploader is empty
    if "file_hash" in st.session_state:
        clear_document_state()

    st.info("Upload a PDF to get started.")


else:

    pdf_bytes = uploaded_file.getvalue()
    file_hash = hashlib.sha256(pdf_bytes).hexdigest()

    # Process only when a different document is uploaded
    if st.session_state.get("file_hash") != file_hash:

        # Remove old document before processing the new one
        clear_document_state()

        with st.spinner("Analyzing your document..."):

            try:
                chunks, index = prepare_document(pdf_bytes)

                st.session_state.chunks = chunks
                st.session_state.index = index
                st.session_state.file_hash = file_hash

                st.success("Document processed successfully!")

            except Exception as e:
                st.error(f"Could not process PDF: {e}")


# Display chat only if a document is successfully processed
if "chunks" in st.session_state and "index" in st.session_state:

    st.subheader("Ask your document")

    # Display previous conversations
    for item in st.session_state.chat_history:

        st.markdown(f"**You:** {item['question']}")
        st.markdown(f"**DocuMind:** {item['answer']}")

        st.caption(
            "Sources: " +
            ", ".join(
                f"Page {page}" for page in item["sources"]
            )
        )

        st.divider()
   
    if st.session_state.get("flag"):
        st.session_state.question_input = ""
        st.session_state.flag = False

    # Question input
    query = st.text_input(
        "Ask a question about your document",
        key="question_input"
    )

    # Ask button
    if st.button("Ask DocuMind"):

        if not query.strip():

            st.warning("Please enter a question.")

        else:

            with st.spinner("Generating answer..."):

                try:
                    answer, sources = answer_question(
                        st.session_state.chunks,
                        st.session_state.index,
                        query
                    )

                    st.session_state.chat_history.append({
                        "question": query,
                        "answer": answer,
                        "sources": sources
                    })

                    st.session_state.flag = True
                    st.rerun()

                except Exception as e:
                    st.error(f"Something went wrong: {e}")