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
   - Ollama runs the 'llama3' model locally (no external API calls)
   - LangChain orchestrates the RAG chain using LCEL (LangChain Expression Language)
   - Chat history is maintained for conversational context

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
from typing import List, Dict
import chromadb
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain_community.chat_models import ChatOllama
from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
from langchain.schema import Document
import traceback

# ============================================================================
# CONFIGURATION CONSTANTS
# ============================================================================
CHROMA_DB_PATH = "./chroma_db"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 100
TOP_K_RETRIEVAL = 3
OLLAMA_MODEL = "llama3"
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"  # FastEmbed default model

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

def check_ollama_connection() -> bool:
    """
    Verify that Ollama is running and accessible.
    
    Returns:
        bool: True if Ollama is running, False otherwise
    """
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        return response.status_code == 200
    except Exception as e:
        return False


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


def create_vector_store(text: str, url: str) -> Chroma:
    """
    Create a ChromaDB vector store from scraped text.
    
    Args:
        text (str): The scraped text content
        url (str): Source URL for metadata
        
    Returns:
        Chroma: Initialized vector store with embeddings
    """
    # Split text into chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""]
    )
    
    chunks = text_splitter.split_text(text)
    
    # Create Document objects with metadata
    documents = [
        Document(
            page_content=chunk,
            metadata={"source": url, "chunk_id": i}
        )
        for i, chunk in enumerate(chunks)
    ]
    
    # Initialize FastEmbed embeddings (local, CPU-optimized)
    embeddings = FastEmbedEmbeddings(model_name=EMBEDDING_MODEL)
    
    # Create or update ChromaDB vector store
    vector_store = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        persist_directory=CHROMA_DB_PATH,
        collection_name="website_content"
    )
    
    return vector_store


def create_rag_chain(vector_store: Chroma):
    """
    Create a Conversational Retrieval Chain using LangChain LCEL.
    
    Args:
        vector_store (Chroma): The vector store for retrieval
        
    Returns:
        ConversationalRetrievalChain: The RAG chain
    """
    # Initialize Ollama LLM
    llm = ChatOllama(
        model=OLLAMA_MODEL,
        temperature=0.7,
        base_url="http://localhost:11434"
    )
    
    # Create retriever
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": TOP_K_RETRIEVAL}
    )
    
    # Initialize conversation memory
    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer"
    )
    
    # Create conversational retrieval chain
    chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=retriever,
        memory=memory,
        return_source_documents=True,
        verbose=False
    )
    
    return chain


# ============================================================================
# STREAMLIT UI
# ============================================================================

def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "rag_chain" not in st.session_state:
        st.session_state.rag_chain = None
    if "vector_store" not in st.session_state:
        st.session_state.vector_store = None
    if "processed_url" not in st.session_state:
        st.session_state.processed_url = None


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
    st.markdown("*Chat with any website using local AI - No external APIs required*")
    
    # Sidebar for URL input
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Check Ollama connection
        if not check_ollama_connection():
            st.error("⚠️ Ollama is not running!")
            st.markdown("""
            **Please start Ollama:**
            1. Open PowerShell
            2. Run: `ollama serve`
            3. In another terminal: `ollama pull llama3`
            """)
            st.stop()
        else:
            st.success("✅ Ollama connected")
        
        st.markdown("---")
        
        # URL Input
        st.subheader("🌐 Website URL")
        url_input = st.text_input(
            "Enter website URL to analyze:",
            placeholder="https://example.com"
        )
        
        process_button = st.button("🔄 Process Website", type="primary", use_container_width=True)
        
        # Display processed URL
        if st.session_state.processed_url:
            st.success(f"✅ Indexed: {st.session_state.processed_url}")
        
        st.markdown("---")
        
        # Info section
        st.subheader("ℹ️ About")
        st.markdown("""
        **Tech Stack:**
        - 🧠 AI: Ollama (llama3)
        - 🗄️ Vector DB: ChromaDB
        - 🔍 Embeddings: FastEmbed
        - 🌐 Scraper: BeautifulSoup4
        - ⚡ Framework: LangChain
        """)
        
        # Clear chat button
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.session_state.rag_chain = None
            st.rerun()
    
    # Main content area
    if process_button:
        # Validate URL
        if not url_input:
            st.error("❌ Please enter a URL")
        elif not validators.url(url_input):
            st.error("❌ Invalid URL format. Please enter a valid URL (e.g., https://example.com)")
        else:
            # Process website
            with st.spinner("🔄 Scraping website and building knowledge base..."):
                try:
                    # Step 1: Scrape website
                    with st.status("Processing website...", expanded=True) as status:
                        st.write("📥 Downloading content...")
                        scraped_text = scrape_website(url_input)
                        st.write(f"✅ Extracted {len(scraped_text)} characters")
                        
                        st.write("🔪 Chunking text...")
                        vector_store = create_vector_store(scraped_text, url_input)
                        st.write(f"✅ Created embeddings")
                        
                        st.write("🤖 Initializing AI chain...")
                        rag_chain = create_rag_chain(vector_store)
                        st.write("✅ Ready to chat!")
                        
                        status.update(label="✅ Website processed successfully!", state="complete")
                    
                    # Update session state
                    st.session_state.vector_store = vector_store
                    st.session_state.rag_chain = rag_chain
                    st.session_state.processed_url = url_input
                    st.session_state.messages = []  # Clear previous messages
                    
                    st.success(f"✅ Successfully indexed: {url_input}")
                    st.balloons()
                    
                except Exception as e:
                    st.error(f"❌ Error processing website: {str(e)}")
                    st.error("Please check the URL and try again.")
                    with st.expander("🔍 Technical Details"):
                        st.code(traceback.format_exc())
    
    # Chat interface
    if st.session_state.rag_chain is not None:
        st.markdown("### 💬 Chat with the Website")
        
        # Display chat history
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # Chat input
        if prompt := st.chat_input("Ask a question about the website..."):
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            
            # Display user message
            with st.chat_message("user"):
                st.markdown(prompt)
            
            # Generate AI response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    try:
                        # Query the RAG chain
                        response = st.session_state.rag_chain({
                            "question": prompt
                        })
                        
                        answer = response["answer"]
                        source_docs = response.get("source_documents", [])
                        
                        # Display answer
                        st.markdown(answer)
                        
                        # Optionally show sources
                        if source_docs:
                            with st.expander("📚 View Sources"):
                                for i, doc in enumerate(source_docs[:3], 1):
                                    st.markdown(f"**Source {i}:**")
                                    st.text(doc.page_content[:200] + "...")
                                    st.markdown("---")
                        
                        # Add assistant response to chat history
                        st.session_state.messages.append({"role": "assistant", "content": answer})
                    
                    except Exception as e:
                        error_msg = f"❌ Error generating response: {str(e)}"
                        st.error(error_msg)
                        st.session_state.messages.append({"role": "assistant", "content": error_msg})
    
    else:
        # Welcome message when no website is processed
        st.info("👈 Please enter a website URL in the sidebar and click 'Process Website' to begin chatting.")
        
        st.markdown("### 🚀 How it works:")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.markdown("""
            **1️⃣ Enter URL**
            - Paste any website URL
            - Click 'Process Website'
            """)
        
        with col2:
            st.markdown("""
            **2️⃣ AI Processing**
            - Scrapes content
            - Creates embeddings
            - Stores in vector DB
            """)
        
        with col3:
            st.markdown("""
            **3️⃣ Chat**
            - Ask questions
            - Get AI-powered answers
            - Based on website content
            """)


# ============================================================================
# APPLICATION ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    main()
