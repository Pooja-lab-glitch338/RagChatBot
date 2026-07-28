"""
================================================================================
PROJECT: Local-RAG Web Intel
AUTHOR: MCA Final Year Project
DATE: 2026
DESCRIPTION: A Streamlit-based web application that allows users to scrape 
             website content and chat with the data using local AI models.
================================================================================

ARCHITECTURE OVERVIEW (For Project Report):
--------------------------------------------
This application implements a Retrieval-Augmented Generation (RAG) pipeline:

1. DATA INGESTION LAYER:
   - BeautifulSoup4 scrapes HTML content from user-provided URLs
   - Text is cleaned and preprocessed for optimal embedding

2. CHUNKING & EMBEDDING LAYER:
   - LangChain's RecursiveCharacterTextSplitter breaks text into 1000-char chunks
   - FastEmbed generates local CPU-optimized embeddings (no GPU required)
   - Embeddings are stored in ChromaDB (persistent vector database)

3. RETRIEVAL LAYER:
   - User queries are converted to embeddings using the same FastEmbed model
   - ChromaDB performs similarity search to find top-3 relevant chunks
   - Retrieved chunks provide context to the LLM

4. GENERATION LAYER:
   - Ollama runs the selected local model (no external API calls)
   - Retrieved chunks + recent chat history are assembled into a grounded prompt
   - Responses are streamed token-by-token for a real-time, ChatGPT-like feel

5. PRESENTATION LAYER:
   - Streamlit provides an intuitive ChatGPT-like interface
   - Real-time streaming responses for better UX

BENEFITS OF THIS ARCHITECTURE:
- 100% Local: No data leaves the machine (privacy-first)
- Cost-effective: No API costs
- Customizable: Full control over the AI pipeline
- Scalable: Can handle multiple websites and large documents
================================================================================
"""

import streamlit as st
import requests
from bs4 import BeautifulSoup
import validators
import hashlib
import uuid
from typing import List, Dict, Tuple
import chromadb
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.chat_models import ChatOllama
from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
from langchain.schema import Document
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from pypdf import PdfReader
import traceback

# ============================================================================
# CONFIGURATION CONSTANTS
# ============================================================================
CHROMA_DB_PATH = "./chroma_db"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 100
TOP_K_RETRIEVAL = 3
CHAT_HISTORY_TURNS = 3  # prior Q&A exchanges included as context for the LLM
# "127.0.0.1" (not "localhost") — resolving "localhost" tries IPv6 first on this
# machine and takes ~2s to fail before falling back to IPv4 on every request.
OLLAMA_BASE_URL = "http://127.0.0.1:11434"
OLLAMA_MODEL = "llama3"
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"  # FastEmbed default model

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def get_ollama_status() -> Tuple[bool, List[str]]:
    """
    Check whether Ollama is running and, if so, list its available models.

    A single request serves both purposes so the sidebar doesn't hit Ollama
    twice on every Streamlit rerun.

    Returns:
        Tuple[bool, List[str]]: (is_connected, model_names)
    """
    try:
        response = requests.get(f"{OLLAMA_BASE_URL}/api/tags", timeout=5)
        response.raise_for_status()
        models = [model["name"] for model in response.json().get("models", [])]
        return True, models
    except Exception:
        return False, []


def scrape_website(url: str) -> str:
    """
    Scrape and extract text content from a given URL.
    
    Args:
        url (str): The URL to scrape
        
    Returns:
        str: Extracted text content
        
    Raises:
        Exception: If scraping fails
    """
    try:
        # Add headers to mimic a browser request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        # Parse HTML content
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        
        # Extract text
        text = soup.get_text(separator=' ', strip=True)
        
        # Clean up whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        if not text or len(text) < 100:
            raise Exception("Insufficient content extracted from website")
        
        return text
    
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to fetch URL: {str(e)}")
    except Exception as e:
        raise Exception(f"Error during scraping: {str(e)}")


def extract_pdf_text(uploaded_file) -> str:
    """
    Extract text content from an uploaded PDF file.

    Args:
        uploaded_file: A Streamlit UploadedFile (file-like object)

    Returns:
        str: Extracted text content

    Raises:
        Exception: If extraction fails or yields no usable text
    """
    try:
        reader = PdfReader(uploaded_file)
        text = "\n\n".join(page.extract_text() or "" for page in reader.pages)
        text = text.strip()

        if not text or len(text) < 100:
            raise Exception("Insufficient text extracted (the PDF may be scanned/image-based)")

        return text
    except Exception as e:
        raise Exception(f"Error extracting PDF text: {str(e)}")


def delete_collection(collection_name: str) -> None:
    """
    Delete a ChromaDB collection if it exists.

    Args:
        collection_name (str): Name of the collection to delete
    """
    if not collection_name:
        return
    try:
        chromadb.PersistentClient(path=CHROMA_DB_PATH).delete_collection(collection_name)
    except Exception:
        pass  # Collection didn't exist yet — nothing to clean up


def chunk_text(text: str, source_name: str) -> List[Document]:
    """
    Split text into overlapping chunks and wrap each as a Document.

    Args:
        text (str): The text to split
        source_name (str): Label identifying where this text came from (URL or filename)

    Returns:
        List[Document]: Chunked documents tagged with source metadata
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = text_splitter.split_text(text)
    return [
        Document(page_content=chunk, metadata={"source": source_name, "chunk_id": i})
        for i, chunk in enumerate(chunks)
    ]


def add_source_to_knowledge_base(text: str, source_name: str) -> int:
    """
    Add a source's text into the session's shared knowledge base.

    Creates the underlying ChromaDB collection on first use. If a source with
    this exact name was already added, its old chunks are replaced rather
    than duplicated, so re-adding a URL/PDF acts as an update.

    Args:
        text (str): Extracted text content (from a website or PDF)
        source_name (str): Human-readable label for this source (URL or filename)

    Returns:
        int: Number of chunks added for this source
    """
    documents = chunk_text(text, source_name)
    embeddings = FastEmbedEmbeddings(model_name=EMBEDDING_MODEL)

    if st.session_state.vector_store is None:
        st.session_state.collection_name = f"kb_{uuid.uuid4().hex[:16]}"
        st.session_state.vector_store = Chroma.from_documents(
            documents=documents,
            embedding=embeddings,
            persist_directory=CHROMA_DB_PATH,
            collection_name=st.session_state.collection_name
        )
    else:
        # Replace any existing chunks for this exact source before re-adding
        st.session_state.vector_store._collection.delete(where={"source": source_name})
        st.session_state.vector_store.add_documents(documents)

    return len(documents)


def upsert_source_record(source_name: str, source_type: str, chunk_count: int) -> None:
    """
    Add or update a source's entry in the session's source list.

    Args:
        source_name (str): URL or filename identifying the source
        source_type (str): "url" or "pdf"
        chunk_count (int): Number of chunks this source contributed
    """
    st.session_state.sources = [s for s in st.session_state.sources if s["name"] != source_name]
    st.session_state.sources.append({"name": source_name, "type": source_type, "chunks": chunk_count})


def retrieve_context(vector_store: Chroma, question: str) -> Tuple[str, List[Document]]:
    """
    Retrieve the chunks most relevant to a question.

    Args:
        vector_store (Chroma): The vector store to search
        question (str): The user's question

    Returns:
        Tuple[str, List[Document]]: Combined context text and the source documents
    """
    docs = vector_store.similarity_search(question, k=TOP_K_RETRIEVAL)
    context = "\n\n".join(doc.page_content for doc in docs)
    return context, docs


def stream_llm_answer(model_name: str, context: str, question: str, chat_history: List[Dict[str, str]]):
    """
    Stream a generated answer token-by-token from Ollama, grounded in the given context.

    Args:
        model_name (str): Ollama model to use for generation
        context (str): Retrieved website content relevant to the question
        question (str): The user's current question
        chat_history (List[Dict[str, str]]): Prior {"role", "content"} messages for conversational context

    Yields:
        str: Incremental text chunks as the model generates them
    """
    llm = ChatOllama(model=model_name, temperature=0.7, base_url=OLLAMA_BASE_URL)

    system_prompt = (
        "You are a helpful assistant answering questions about a specific website. "
        "Use ONLY the context below to answer — if the answer isn't in the context, "
        "say you don't know.\n\n"
        f"Context:\n{context}"
    )

    messages = [SystemMessage(content=system_prompt)]
    for msg in chat_history[-(CHAT_HISTORY_TURNS * 2):]:
        if msg["role"] == "user":
            messages.append(HumanMessage(content=msg["content"]))
        else:
            messages.append(AIMessage(content=msg["content"]))
    messages.append(HumanMessage(content=question))

    for chunk in llm.stream(messages):
        if chunk.content:
            yield chunk.content


# ============================================================================
# STREAMLIT UI
# ============================================================================

def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "vector_store" not in st.session_state:
        st.session_state.vector_store = None
    if "collection_name" not in st.session_state:
        st.session_state.collection_name = None
    if "sources" not in st.session_state:
        st.session_state.sources = []  # List[{"name": str, "type": "url"|"pdf", "chunks": int}]


def main():
    """Main application entry point."""
    
    # Page configuration
    st.set_page_config(
        page_title="Local-RAG Web Intel",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    initialize_session_state()
    
    # Header
    st.title("🤖 Local-RAG Web Intel")
    st.markdown("*Chat with websites and PDFs using local AI - No external APIs required*")
    
    # Sidebar for URL input
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Check Ollama connection — determines AI mode vs. No-AI (search-only) mode
        ai_mode, available_models = get_ollama_status()

        if ai_mode:
            st.success("✅ Ollama connected — 🤖 AI Mode")
        else:
            st.warning("⚠️ Ollama not running — 🔍 No-AI Mode")
            st.caption(
                "You can still add sources and search your knowledge base — "
                "answers will be relevant passages instead of AI-generated text. "
                "Start Ollama (`ollama serve`) to switch to AI mode automatically."
            )

        st.markdown("---")

        # Model Selection (only relevant in AI mode)
        selected_model = OLLAMA_MODEL
        if ai_mode:
            st.subheader("🧠 Model")
            if available_models:
                default_index = available_models.index(OLLAMA_MODEL) if OLLAMA_MODEL in available_models else 0
                selected_model = st.selectbox(
                    "Choose Ollama model:",
                    options=available_models,
                    index=default_index,
                    key="selected_model"
                )
            else:
                st.warning("⚠️ No models found. Run `ollama pull llama3`.")

            st.markdown("---")

        # Add a website
        st.subheader("🌐 Add Website")
        url_input = st.text_input(
            "Website URL:",
            placeholder="https://example.com",
            key="url_input"
        )
        add_url_button = st.button("➕ Add Website", type="primary", use_container_width=True)

        st.markdown("---")

        # Add PDF(s)
        st.subheader("📄 Add PDF")
        uploaded_pdfs = st.file_uploader(
            "Upload PDF file(s):",
            type=["pdf"],
            accept_multiple_files=True,
            key="pdf_uploader"
        )
        add_pdf_button = st.button(
            "➕ Add PDF(s)", type="primary", use_container_width=True,
            disabled=not uploaded_pdfs
        )

        st.markdown("---")

        # Knowledge base contents
        num_sources = len(st.session_state.sources)
        st.subheader(f"📚 Knowledge Base ({num_sources} source{'s' if num_sources != 1 else ''})")
        if st.session_state.sources:
            for src in st.session_state.sources:
                icon = "🌐" if src["type"] == "url" else "📄"
                st.caption(f"{icon} {src['name']} — {src['chunks']} chunks")
        else:
            st.caption("No sources added yet.")

        st.markdown("---")

        # Info section
        st.subheader("ℹ️ About")
        st.markdown("""
        **Tech Stack:**
        - 🧠 AI: Ollama (llama3)
        - 🗄️ Vector DB: ChromaDB
        - 🔍 Embeddings: FastEmbed
        - 🌐 Scraper: BeautifulSoup4
        - 📄 PDF: pypdf
        - ⚡ Framework: LangChain
        """)

        # Clear buttons
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("🗑️ Clear Chat", use_container_width=True):
                st.session_state.messages = []
                st.rerun()
        with col_b:
            if st.button("🧹 Clear KB", use_container_width=True):
                delete_collection(st.session_state.collection_name)
                st.session_state.vector_store = None
                st.session_state.collection_name = None
                st.session_state.sources = []
                st.session_state.messages = []
                st.rerun()
    
    # Main content area

    # Add a website to the knowledge base
    if add_url_button:
        if not url_input:
            st.error("❌ Please enter a URL")
        elif not validators.url(url_input):
            st.error("❌ Invalid URL format. Please enter a valid URL (e.g., https://example.com)")
        else:
            with st.spinner(f"🔄 Adding {url_input}..."):
                try:
                    with st.status("Adding website to knowledge base...", expanded=True) as status:
                        st.write("📥 Downloading content...")
                        scraped_text = scrape_website(url_input)
                        st.write(f"✅ Extracted {len(scraped_text)} characters")

                        st.write("🔪 Chunking & embedding...")
                        chunk_count = add_source_to_knowledge_base(scraped_text, url_input)
                        upsert_source_record(url_input, "url", chunk_count)
                        st.write(f"✅ Added {chunk_count} chunks")

                        status.update(label="✅ Website added!", state="complete")

                    st.session_state.messages = []  # Reset chat since the knowledge base changed
                    st.success(f"✅ Added: {url_input}")
                    st.rerun()

                except Exception as e:
                    st.error(f"❌ Error processing website: {str(e)}")
                    st.error("Please check the URL and try again.")
                    with st.expander("🔍 Technical Details"):
                        st.code(traceback.format_exc())

    # Add uploaded PDF(s) to the knowledge base
    if add_pdf_button and uploaded_pdfs:
        with st.spinner("🔄 Adding PDF(s)..."):
            had_error = False
            for pdf_file in uploaded_pdfs:
                try:
                    with st.status(f"Adding {pdf_file.name}...", expanded=True) as status:
                        st.write("📥 Extracting text...")
                        pdf_text = extract_pdf_text(pdf_file)
                        st.write(f"✅ Extracted {len(pdf_text)} characters")

                        st.write("🔪 Chunking & embedding...")
                        chunk_count = add_source_to_knowledge_base(pdf_text, pdf_file.name)
                        upsert_source_record(pdf_file.name, "pdf", chunk_count)
                        st.write(f"✅ Added {chunk_count} chunks")

                        status.update(label=f"✅ {pdf_file.name} added!", state="complete")

                except Exception as e:
                    had_error = True
                    st.error(f"❌ Error processing {pdf_file.name}: {str(e)}")
                    with st.expander("🔍 Technical Details"):
                        st.code(traceback.format_exc())

            st.session_state.messages = []  # Reset chat since the knowledge base changed
            if not had_error:
                st.success(f"✅ Added {len(uploaded_pdfs)} PDF(s)")
            st.rerun()
    
    # Chat interface
    if st.session_state.vector_store is not None:
        mode_label = "🤖 AI Mode" if ai_mode else "🔍 No-AI (Search) Mode"
        st.markdown(f"### 💬 Chat with your Knowledge Base — {mode_label}")

        # Display chat history
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        # Chat input
        if prompt := st.chat_input("Ask a question about your sources..."):
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})

            # Display user message
            with st.chat_message("user"):
                st.markdown(prompt)

            # Generate a response
            with st.chat_message("assistant"):
                if ai_mode:
                    # AI Mode: retrieve context, then stream the generated answer
                    try:
                        with st.spinner("🔍 Retrieving relevant context..."):
                            context, source_docs = retrieve_context(st.session_state.vector_store, prompt)

                        history_for_prompt = st.session_state.messages[:-1]  # exclude the current question
                        answer = st.write_stream(
                            stream_llm_answer(selected_model, context, prompt, history_for_prompt)
                        )

                        if source_docs:
                            with st.expander("📚 View Sources"):
                                for i, doc in enumerate(source_docs, 1):
                                    st.markdown(f"**Source {i}:** _{doc.metadata.get('source', 'unknown')}_")
                                    st.text(doc.page_content[:200] + "...")
                                    st.markdown("---")

                        st.session_state.messages.append({"role": "assistant", "content": answer})

                    except Exception as e:
                        error_msg = f"❌ Error generating response: {str(e)}"
                        st.error(error_msg)
                        st.session_state.messages.append({"role": "assistant", "content": error_msg})
                else:
                    # No-AI Mode: no LLM available, fall back to semantic search
                    # over the indexed content and show the raw matching passages.
                    with st.spinner("🔍 Searching..."):
                        try:
                            results = st.session_state.vector_store.similarity_search(
                                prompt, k=TOP_K_RETRIEVAL
                            )

                            if not results:
                                answer = "No matching content found for that query."
                            else:
                                parts = [
                                    "*🔍 No-AI mode: showing the most relevant passages "
                                    "from the site (not AI-generated).*"
                                ]
                                for i, doc in enumerate(results, 1):
                                    source = doc.metadata.get("source", "unknown")
                                    parts.append(f"**Match {i}** _(from {source})_\n\n{doc.page_content.strip()}")
                                answer = "\n\n---\n\n".join(parts)

                            st.markdown(answer)
                            st.session_state.messages.append({"role": "assistant", "content": answer})

                        except Exception as e:
                            error_msg = f"❌ Error searching content: {str(e)}"
                            st.error(error_msg)
                            st.session_state.messages.append({"role": "assistant", "content": error_msg})

    else:
        # Welcome message when the knowledge base is empty
        st.info("👈 Add a website URL or upload PDF(s) in the sidebar to start building your knowledge base.")

        st.markdown("### 🚀 How it works:")
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("""
            **1️⃣ Add Sources**
            - Paste website URLs
            - Upload PDF files
            - Mix as many as you like
            """)

        with col2:
            st.markdown("""
            **2️⃣ AI Processing**
            - Extracts content
            - Creates embeddings
            - Stores in vector DB
            """)

        with col3:
            st.markdown("""
            **3️⃣ Chat**
            - Ask questions
            - Get answers grounded in all your sources
            - See which source each answer came from
            """)


# ============================================================================
# APPLICATION ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    main()
