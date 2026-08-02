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
import re
import json
import html as html_lib
import numpy as np
import pandas as pd
from datetime import datetime
from typing import List, Dict, Tuple, Optional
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
# CPU-only inference is slow per token, so keeping small talk short measurably
# cuts response time — only substantive questions need a fuller answer.
CONCISE_INSTRUCTION = (
    "Keep casual greetings or small talk to one short sentence. "
    "Only give a longer, detailed answer when the question actually needs it."
)
OLLAMA_MODEL = "llama3"
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"  # FastEmbed default model
DEFAULT_TEMPERATURE = 0.7
SUMMARY_BATCH_SIZE = 6  # chunks per intermediate map-summary call; keeps each prompt small & fast

# Lexicon-based sentiment detection (kept local/offline, no extra ML dependency).
# Matched as whole words (see analyze_sentiment) so e.g. "fun" never matches
# inside "function" — inflected forms (enjoy/enjoying/enjoyed) are listed
# explicitly since word-boundary matching won't catch them from a shared root.
POSITIVE_WORDS = [
    "good", "great", "awesome", "excellent", "amazing", "wonderful", "fantastic",
    "happy", "love", "loved", "loving", "perfect", "brilliant", "nice", "beautiful",
    "glad", "excited", "exciting", "enjoy", "enjoying", "enjoyed", "enjoyable",
    "fun", "cool", "best", "super", "thrilled", "delighted", "delightful",
    "pleased", "satisfied", "impressed", "grateful", "relaxed", "relaxing",
    "positive", "yay", "fabulous", "terrific",
]
NEGATIVE_WORDS = [
    "bad", "terrible", "awful", "horrible", "sad", "hate", "hated", "angry",
    "disappointed", "disappointing", "frustrated", "frustrating", "annoying",
    "annoyed", "poor", "worst", "worse", "upset", "worried", "worrying", "worries",
    "dislike", "bored", "boring", "sucks", "sucked", "fail", "failed", "failing",
    "problem", "depressed", "depressing", "unhappy", "miserable",
]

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


def remove_source_from_knowledge_base(source_name: str) -> None:
    """
    Remove a single source's chunks from the knowledge base, leaving the rest
    intact. If it was the last remaining source, the whole collection is torn
    down too, so no empty orphaned collection is left on disk.

    Args:
        source_name (str): URL or filename identifying the source to remove
    """
    if st.session_state.vector_store is not None:
        st.session_state.vector_store._collection.delete(where={"source": source_name})

    st.session_state.sources = [s for s in st.session_state.sources if s["name"] != source_name]

    if not st.session_state.sources:
        delete_collection(st.session_state.collection_name)
        st.session_state.vector_store = None
        st.session_state.collection_name = None

    st.session_state.messages = []  # Knowledge base changed, reset chat


def get_source_chunks(vector_store: Chroma, source_name: str) -> List[Document]:
    """
    Fetch every chunk belonging to a specific source, in original order —
    used for summarization, where we want full coverage of one source rather
    than a top-k similarity match.

    Args:
        vector_store (Chroma): The vector store to read from
        source_name (str): The source to fetch all chunks for

    Returns:
        List[Document]: All chunks for that source, ordered by chunk_id
    """
    raw = vector_store._collection.get(where={"source": source_name})
    docs = [
        Document(page_content=content, metadata=meta)
        for content, meta in zip(raw["documents"], raw["metadatas"])
    ]
    docs.sort(key=lambda d: d.metadata.get("chunk_id", 0))
    return docs


def analyze_sentiment(text: str) -> str:
    """
    Detect whether a message reads as positive, negative, or neutral, using
    a simple keyword lexicon (no external ML model needed).

    Args:
        text (str): The message to analyze

    Returns:
        str: "positive", "negative", or "neutral"
    """
    text_lower = text.lower()
    # Whole-word matching — plain substring containment would match "fun"
    # inside "function", "sad" inside a longer unrelated word, etc.
    words_in_text = set(re.findall(r"[a-z']+", text_lower))
    positive_count = sum(1 for word in POSITIVE_WORDS if word in words_in_text)
    negative_count = sum(1 for word in NEGATIVE_WORDS if word in words_in_text)

    if positive_count > negative_count:
        return "positive"
    elif negative_count > positive_count:
        return "negative"
    return "neutral"


def extract_name(text: str) -> Optional[str]:
    """
    Try to extract the user's name from a message like "my name is X".

    Args:
        text (str): The message to check

    Returns:
        Optional[str]: The extracted name, or None if no pattern matched
    """
    patterns = [
        r"i am ([a-z]+)",
        r"my name is ([a-z]+)",
        r"call me ([a-z]+)",
        r"i'm ([a-z]+)",
    ]
    for pattern in patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return match.group(1).capitalize()
    return None


def rule_based_reply(message: str, user_name: Optional[str] = None, sentiment: Optional[str] = None) -> str:
    """
    Simple pattern-matching reply used when neither AI nor a knowledge base is
    available, so the chat still responds to basic conversational input
    instead of being blocked entirely.

    Args:
        message (str): The user's message
        user_name (Optional[str]): The user's name, if known, for a personalized reply
        sentiment (Optional[str]): Pre-computed sentiment ("positive"/"negative"/"neutral");
            computed from `message` if not provided

    Returns:
        str: A canned reply based on simple keyword matching, acknowledging sentiment when relevant
    """
    text = message.lower().strip()
    name_suffix = f", {user_name}" if user_name else ""

    if any(text.startswith(g) for g in ("hi", "hello", "hey", "yo")):
        return f"Hello{name_suffix}! 👋 I have no AI model and no documents right now, so I can only handle simple greetings."
    if any(word in text for word in ("bye", "goodbye", "see you")):
        return f"Goodbye{name_suffix}! 👋"
    if any(word in text for word in ("thank", "thanks")):
        return "You're welcome! 😊"

    if sentiment is None:
        sentiment = analyze_sentiment(message)

    hint = (
        "Add a website/PDF in the sidebar, or start Ollama (`ollama serve`) and switch "
        "chat mode to Auto/Force AI, to unlock full answers."
    )

    if sentiment == "positive":
        return f"😊 That's great to hear{name_suffix}! I can't chat properly without AI or documents yet, though — {hint}"
    elif sentiment == "negative":
        return f"😔 Sorry to hear that{name_suffix}. I wish I could help more, but I don't have AI access right now — {hint}"
    else:
        return f"I don't have an AI model or documents to search right now, so I can't answer that yet. {hint}"


def diversified_similarity_search(vector_store: Chroma, question: str, k: int = TOP_K_RETRIEVAL) -> List[Document]:
    """
    Retrieve the most relevant chunks, capping how many can come from any
    single source so a comparison question ("how does X differ from Y?")
    gets material from more than one source when relevant — still ordered
    by relevance, not forced diversity for its own sake.

    Args:
        vector_store (Chroma): The vector store to search
        question (str): The user's question
        k (int): Target number of chunks to return

    Returns:
        List[Document]: Up to k chunks, diversified by source where possible
    """
    candidates = vector_store.similarity_search(question, k=k * 2)
    per_source_count: Dict[str, int] = {}
    diversified = []
    for doc in candidates:
        source = doc.metadata.get("source", "unknown")
        if per_source_count.get(source, 0) < max(1, k // 2):
            diversified.append(doc)
            per_source_count[source] = per_source_count.get(source, 0) + 1
        if len(diversified) >= k:
            break
    return diversified or candidates[:k]


def retrieve_context(vector_store: Chroma, question: str) -> Tuple[str, List[Document]]:
    """
    Retrieve the chunks most relevant to a question, tagged by source so the
    model can explicitly compare/cite across sources.

    Args:
        vector_store (Chroma): The vector store to search
        question (str): The user's question

    Returns:
        Tuple[str, List[Document]]: Combined, source-tagged context text and the source documents
    """
    docs = diversified_similarity_search(vector_store, question, TOP_K_RETRIEVAL)
    context = "\n\n".join(
        f"[Source: {doc.metadata.get('source', 'unknown')}]\n{doc.page_content}"
        for doc in docs
    )
    return context, docs


def compute_embedding_projection(vector_store: Chroma) -> Optional[pd.DataFrame]:
    """
    Project every chunk's embedding down to 2D (via a plain-numpy PCA, no
    extra dependency) for visualization — lets you see how chunks cluster by
    meaning and by source.

    Args:
        vector_store (Chroma): The vector store to read embeddings from

    Returns:
        Optional[pd.DataFrame]: Columns x, y, source, preview — or None if
            there are fewer than 2 chunks to project
    """
    raw = vector_store._collection.get(include=["embeddings", "metadatas", "documents"])
    embeddings = np.array(raw["embeddings"])
    if len(embeddings) < 2:
        return None

    centered = embeddings - embeddings.mean(axis=0)
    cov = np.cov(centered, rowvar=False)
    eigvals, eigvecs = np.linalg.eigh(cov)
    top2 = eigvecs[:, np.argsort(eigvals)[-2:]]
    projected = centered @ top2

    return pd.DataFrame({
        "x": projected[:, 0],
        "y": projected[:, 1],
        "source": [m.get("source", "unknown") for m in raw["metadatas"]],
        "preview": [doc[:80] + "..." for doc in raw["documents"]],
    })


def _stream_chat_response(
    model_name: str,
    system_prompt: str,
    question: str,
    chat_history: List[Dict[str, str]],
    temperature: float = DEFAULT_TEMPERATURE
):
    """
    Stream a response token-by-token from Ollama for a given system prompt.

    Args:
        model_name (str): Ollama model to use for generation
        system_prompt (str): Instructions/context that shape how the model should answer
        question (str): The user's current question
        chat_history (List[Dict[str, str]]): Prior {"role", "content"} messages for conversational context
        temperature (float): Model creativity — lower is more focused, higher is more creative

    Yields:
        str: Incremental text chunks as the model generates them
    """
    llm = ChatOllama(model=model_name, temperature=temperature, base_url=OLLAMA_BASE_URL)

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


def _name_instruction(user_name: Optional[str]) -> str:
    """Build a short system-prompt clause telling the model the user's name, if known."""
    if not user_name:
        return ""
    return f" The user's name is {user_name} — address them by name when it feels natural."


def stream_llm_answer(
    model_name: str,
    context: str,
    question: str,
    chat_history: List[Dict[str, str]],
    temperature: float = DEFAULT_TEMPERATURE,
    user_name: Optional[str] = None
):
    """
    Stream an answer grounded in retrieved context (RAG mode — a knowledge base exists).

    Args:
        model_name (str): Ollama model to use for generation
        context (str): Retrieved content relevant to the question
        question (str): The user's current question
        chat_history (List[Dict[str, str]]): Prior {"role", "content"} messages for conversational context
        temperature (float): Model creativity — lower is more focused, higher is more creative
        user_name (Optional[str]): The user's name, if known, for personalized replies

    Yields:
        str: Incremental text chunks as the model generates them
    """
    system_prompt = (
        "You are a helpful assistant answering questions about specific sources (websites/PDFs). "
        "Use ONLY the context below to answer — if the answer isn't in the context, say you don't "
        "know. Each snippet is labeled with the source it came from. If the context includes more "
        "than one distinct source and the question invites comparison, explicitly compare what each "
        "source says and note agreements or differences. " + CONCISE_INSTRUCTION + _name_instruction(user_name) + "\n\n"
        f"Context:\n{context}"
    )
    yield from _stream_chat_response(model_name, system_prompt, question, chat_history, temperature)


def stream_general_answer(
    model_name: str,
    question: str,
    chat_history: List[Dict[str, str]],
    temperature: float = DEFAULT_TEMPERATURE,
    user_name: Optional[str] = None
):
    """
    Stream a general-purpose answer when no knowledge base has been added yet.

    Args:
        model_name (str): Ollama model to use for generation
        question (str): The user's current question
        chat_history (List[Dict[str, str]]): Prior {"role", "content"} messages for conversational context
        temperature (float): Model creativity — lower is more focused, higher is more creative
        user_name (Optional[str]): The user's name, if known, for personalized replies

    Yields:
        str: Incremental text chunks as the model generates them
    """
    system_prompt = (
        "You are a helpful general-purpose AI assistant. No website or PDF has been "
        "added yet, so answer from your own general knowledge. If relevant, mention "
        "that adding a source in the sidebar lets you answer questions about that "
        "specific content instead. " + CONCISE_INSTRUCTION + _name_instruction(user_name)
    )
    yield from _stream_chat_response(model_name, system_prompt, question, chat_history, temperature)


def _summarize_batch(model_name: str, docs: List[Document], temperature: float) -> str:
    """
    Non-streaming helper: summarize one small batch of chunks. Kept as a
    single blocking call (not streamed) since it's just an intermediate
    "map" step — only the final combined summary needs to stream to the UI.
    """
    content = "\n\n".join(doc.page_content for doc in docs)
    llm = ChatOllama(model=model_name, temperature=temperature, base_url=OLLAMA_BASE_URL)
    response = llm.invoke([
        SystemMessage(content=f"Summarize the following excerpt concisely, in 2-4 sentences:\n\n{content}"),
        HumanMessage(content="Summarize this excerpt.")
    ])
    return response.content


def stream_summary(model_name: str, source_name: str, docs: List[Document], temperature: float = DEFAULT_TEMPERATURE):
    """
    Stream a summary covering the full content of one specific source (not a
    top-k similarity subset — every chunk that source contributed).

    Large sources are summarized in small batches first (map), then the
    batch summaries are combined into one final summary (reduce). Stuffing
    every chunk into a single prompt scales badly — a ~60-chunk document can
    take well over a minute in one call and risks exceeding the model's
    context window — whereas each small batch call stays fast and bounded.

    Args:
        model_name (str): Ollama model to use for generation
        source_name (str): The source being summarized (for the prompt's context)
        docs (List[Document]): All chunks belonging to that source
        temperature (float): Model creativity — lower is more focused, higher is more creative

    Yields:
        str: Incremental text chunks as the model generates them
    """
    if len(docs) <= SUMMARY_BATCH_SIZE:
        content = "\n\n".join(doc.page_content for doc in docs)
    else:
        batch_summaries = [
            _summarize_batch(model_name, docs[i:i + SUMMARY_BATCH_SIZE], temperature)
            for i in range(0, len(docs), SUMMARY_BATCH_SIZE)
        ]
        content = "\n\n".join(batch_summaries)

    system_prompt = (
        f"You are a helpful assistant. Write a clear, well-organized summary of the following "
        f"content from '{source_name}'. Cover the main points concisely.\n\n"
        f"Content:\n{content}"
    )
    yield from _stream_chat_response(model_name, system_prompt, "Please summarize this.", [], temperature)


def generate_followups(model_name: str, question: str, answer: str, temperature: float = DEFAULT_TEMPERATURE) -> List[str]:
    """
    Suggest 1-2 short follow-up questions based on the exchange just had.
    Best-effort: any failure (Ollama hiccup, unparsable output) just yields no
    suggestions rather than breaking the chat turn that already succeeded.

    Args:
        model_name (str): Ollama model to use for generation
        question (str): The user's question just asked
        answer (str): The answer just given
        temperature (float): Model creativity — lower is more focused, higher is more creative

    Returns:
        List[str]: Up to 2 short follow-up questions (possibly empty)
    """
    system_prompt = (
        "Based on the question and answer below, suggest exactly 2 short, natural follow-up "
        "questions the user might ask next. Reply with ONLY the 2 questions, one per line, "
        "no numbering, no extra commentary."
    )
    try:
        llm = ChatOllama(model=model_name, temperature=temperature, base_url=OLLAMA_BASE_URL)
        response = llm.invoke([
            SystemMessage(content=system_prompt),
            HumanMessage(content=f"Question: {question}\nAnswer: {answer}")
        ])
        lines = [line.strip("-•* ").strip() for line in response.content.split("\n") if line.strip()]
        return lines[:2]
    except Exception:
        return []


# ============================================================================
# STREAMLIT UI
# ============================================================================

def inject_custom_css():
    """
    Inject scoped CSS for purely decorative elements (cards, chips, sentiment
    bar) plus a few safe global tweaks (button/chat-bubble rounding). Native
    Streamlit widgets are never targeted structurally, so their behavior is
    unaffected — this only changes appearance.
    """
    st.markdown("""
    <style>
    .stButton > button, .stDownloadButton > button {
        border-radius: 10px;
        transition: transform 0.05s ease-in-out;
    }
    .stButton > button:hover, .stDownloadButton > button:hover {
        transform: translateY(-1px);
    }
    [data-testid="stChatMessage"] {
        border-radius: 14px;
    }
    .rag-chip {
        display: inline-flex;
        align-items: center;
        gap: 0.4rem;
        background: #EEF0FB;
        border: 1px solid #D9DCF5;
        border-radius: 999px;
        padding: 0.25rem 0.7rem;
        margin: 0.15rem 0.25rem 0.15rem 0;
        font-size: 0.85rem;
        color: #1E1B4B;
    }
    .rag-step-card {
        background: #FAFAFF;
        border: 1px solid #E3E5F5;
        border-radius: 14px;
        padding: 1rem 1.1rem;
        height: 100%;
    }
    .rag-step-card h4 {
        margin: 0 0 0.5rem 0;
        color: #4F46E5;
    }
    .rag-sentiment-bar {
        display: flex;
        height: 10px;
        border-radius: 6px;
        overflow: hidden;
        margin: 0.35rem 0 0.15rem 0;
        background: #E5E7EB;
    }
    .rag-sentiment-bar .pos { background: #22C55E; }
    .rag-sentiment-bar .neu { background: #CBD5E1; }
    .rag-sentiment-bar .neg { background: #EF4444; }
    </style>
    """, unsafe_allow_html=True)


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
    if "temperature" not in st.session_state:
        st.session_state.temperature = DEFAULT_TEMPERATURE
    if "user_name" not in st.session_state:
        st.session_state.user_name = None
    if "sentiment_history" not in st.session_state:
        st.session_state.sentiment_history = {"positive": 0, "negative": 0, "neutral": 0}
    if "conversation_start" not in st.session_state:
        st.session_state.conversation_start = datetime.now()


def _render_followup_chips(model_name: str, question: str, answer: str) -> None:
    """
    Show clickable follow-up question suggestions under an answer. Clicking
    one queues it as the next prompt (via session state + rerun) so it's
    processed exactly like the user had typed and submitted it themselves.

    Args:
        model_name (str): Ollama model to use for generating suggestions
        question (str): The question just asked
        answer (str): The answer just given
    """
    followups = generate_followups(model_name, question, answer, st.session_state.temperature)
    if not followups:
        return

    st.caption("You might also ask:")
    cols = st.columns(len(followups))
    for i, followup in enumerate(followups):
        with cols[i]:
            if st.button(followup, key=f"followup_{len(st.session_state.messages)}_{i}"):
                st.session_state.pending_prompt = followup
                st.rerun()


def main():
    """Main application entry point."""
    
    # Page configuration
    st.set_page_config(
        page_title="Local-RAG Web Intel",
        page_icon="🕵️",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    inject_custom_css()

    initialize_session_state()

    # Header
    st.title("🕵️ Local-RAG Web Intel")
    st.markdown("*Chat with websites and PDFs using local AI - No external APIs required*")
    
    # Sidebar for URL input
    with st.sidebar:
        st.header("⚙️ Configuration")

        with st.container(border=True):
            # Actual Ollama connectivity — used by "Auto" mode and to warn about forced modes
            actual_ai_mode, available_models = get_ollama_status()

            if actual_ai_mode:
                st.success("✅ Ollama connected")
            else:
                st.warning("⚠️ Ollama not running")

            # Manual mode override — lets you demo either mode on demand without
            # actually having to stop Ollama.
            mode_choice = st.radio(
                "Chat mode:",
                options=["Auto", "Force AI", "Force No-AI"],
                index=0,
                key="mode_choice"
            )

            if mode_choice == "Force AI":
                ai_mode = True
            elif mode_choice == "Force No-AI":
                ai_mode = False
            else:
                ai_mode = actual_ai_mode

            if ai_mode and not actual_ai_mode:
                st.error("🚫 AI Mode is forced on, but Ollama isn't reachable — chat will fail until you start it.")
            elif ai_mode:
                st.caption("🤖 AI Mode active")
            else:
                st.caption("🔍 No-AI (Search) Mode active")

        # Model Selection (only relevant in AI mode)
        selected_model = OLLAMA_MODEL
        if ai_mode:
            with st.container(border=True):
                st.subheader("🧠 Model")
                if available_models:
                    default_index = available_models.index(OLLAMA_MODEL) if OLLAMA_MODEL in available_models else 0
                    selected_model = st.selectbox(
                        "Choose Ollama model:",
                        options=available_models,
                        index=default_index,
                        key="selected_model"
                    )
                elif actual_ai_mode:
                    st.warning("⚠️ No models found. Run `ollama pull llama3`.")
                else:
                    st.warning("⚠️ Ollama not reachable — can't list models.")

                st.slider(
                    "Creativity",
                    min_value=0.0,
                    max_value=1.0,
                    step=0.1,
                    help="Lower = more focused/factual, higher = more creative",
                    key="temperature"
                )

        with st.container(border=True):
            # Add a website
            st.subheader("🌐 Add Website")
            url_input = st.text_input(
                "Website URL:",
                placeholder="https://example.com",
                key="url_input"
            )
            add_url_button = st.button("➕ Add Website", type="primary", use_container_width=True)

        with st.container(border=True):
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

        with st.container(border=True):
            # Knowledge base contents
            num_sources = len(st.session_state.sources)
            st.subheader(f"📚 Knowledge Base ({num_sources} source{'s' if num_sources != 1 else ''})")
            if st.session_state.sources:
                for idx, src in enumerate(st.session_state.sources):
                    icon = "🌐" if src["type"] == "url" else "📄"
                    st.markdown(
                        f'<span class="rag-chip">{icon} {html_lib.escape(src["name"])} '
                        f'· {src["chunks"]} chunks</span>',
                        unsafe_allow_html=True
                    )
                    col_summarize, col_remove = st.columns(2)
                    with col_summarize:
                        if st.button(
                            "📝 Summarize", key=f"summarize_src_{idx}",
                            help="Summarize this source", disabled=not ai_mode,
                            use_container_width=True
                        ):
                            st.session_state.pending_action = {"type": "summarize", "source": src["name"]}
                            st.rerun()
                    with col_remove:
                        if st.button(
                            "✕ Remove", key=f"remove_src_{idx}",
                            help=f"Remove {src['name']}", use_container_width=True
                        ):
                            remove_source_from_knowledge_base(src["name"])
                            st.rerun()
                    if idx < len(st.session_state.sources) - 1:
                        st.markdown("<div style='margin-bottom:0.5rem'></div>", unsafe_allow_html=True)
            else:
                st.caption("No sources added yet.")

        with st.container(border=True):
            # Analytics
            st.subheader("📊 Analytics")
            duration = datetime.now() - st.session_state.conversation_start
            minutes = int(duration.total_seconds() / 60)
            user_msg_count = sum(1 for m in st.session_state.messages if m["role"] == "user")

            total_sentiments = sum(st.session_state.sentiment_history.values())

            col_msg, col_dur = st.columns(2)
            with col_msg:
                st.metric("💬 Messages", user_msg_count)
            with col_dur:
                st.metric("⏱️ Duration", f"{minutes} min")

            if total_sentiments > 0:
                pos_pct = st.session_state.sentiment_history["positive"] / total_sentiments * 100
                neu_pct = st.session_state.sentiment_history["neutral"] / total_sentiments * 100
                neg_pct = st.session_state.sentiment_history["negative"] / total_sentiments * 100

                st.markdown(
                    f'<div class="rag-sentiment-bar">'
                    f'<div class="pos" style="width:{pos_pct}%"></div>'
                    f'<div class="neu" style="width:{neu_pct}%"></div>'
                    f'<div class="neg" style="width:{neg_pct}%"></div>'
                    f'</div>',
                    unsafe_allow_html=True
                )
                st.caption(f"😊 {pos_pct:.0f}% · 😐 {neu_pct:.0f}% · 😔 {neg_pct:.0f}%")
            else:
                st.caption("Send a message to see your sentiment breakdown here.")
            if st.session_state.user_name:
                st.caption(f"👤 Chatting with: {st.session_state.user_name}")

            if st.session_state.messages:
                chat_export = {
                    "user": st.session_state.user_name,
                    "start_time": st.session_state.conversation_start.isoformat(),
                    "messages": st.session_state.messages,
                    "sentiment_summary": st.session_state.sentiment_history,
                }
                st.download_button(
                    "💾 Export Chat",
                    data=json.dumps(chat_export, indent=2),
                    file_name=f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json",
                    use_container_width=True
                )

        with st.container(border=True):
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
                    st.session_state.user_name = None
                    st.session_state.sentiment_history = {"positive": 0, "negative": 0, "neutral": 0}
                    st.session_state.conversation_start = datetime.now()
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
    
    # Chat interface — always available. What happens depends on what's ready:
    # AI + knowledge base -> grounded RAG answers
    # AI only             -> general chat, no document grounding
    # knowledge base only -> semantic search, no AI generation
    # neither             -> basic rule-based replies (greetings etc.)
    has_kb = st.session_state.vector_store is not None

    # A single mode badge, reused in the header AND the (always-pinned-to-bottom)
    # chat input placeholder — so the active mode stays visible no matter how
    # far you've scrolled, instead of only showing at the top of the page.
    if ai_mode and has_kb:
        mode_badge = "🤖 AI"
    elif ai_mode and not has_kb:
        mode_badge = "🤖 AI (general)"
    elif not ai_mode and has_kb:
        mode_badge = "🔍 Search"
    else:
        mode_badge = "⚙️ Basic"

    if has_kb:
        st.markdown(f"### 💬 Chat with your Knowledge Base — {mode_badge} Mode")
    elif ai_mode:
        st.markdown(f"### 💬 General Chat — {mode_badge} Mode (no sources added yet)")
        st.caption("Add a website or PDF in the sidebar to chat with your own documents instead.")
    else:
        st.markdown(f"### 💬 Chat — {mode_badge} Mode (basic replies only)")
        st.caption(
            "No AI model and no documents yet, so I can only handle simple greetings. "
            "Add a source, or start Ollama and switch chat mode to Auto/Force AI, to unlock real answers."
        )

    # Embedding map — visualizes how your chunks cluster in vector space
    if has_kb:
        with st.expander("🗺️ View Knowledge Base Map (embedding visualization)"):
            projection_df = compute_embedding_projection(st.session_state.vector_store)
            if projection_df is not None:
                st.scatter_chart(projection_df, x="x", y="y", color="source", height=400)
                st.caption(
                    "Each point is one chunk of text, projected from high-dimensional embedding "
                    "space down to 2D. Points that sit close together are semantically similar — "
                    "this is the same vector math the chatbot uses to find relevant passages."
                )
            else:
                st.caption("Add more content to see the embedding map (need at least 2 chunks).")

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Resolve this turn's prompt: a pending "Summarize" click, a clicked
    # follow-up suggestion, or normal typed input — in that priority order.
    # st.chat_input is always called (it must be, to stay rendered/pinned to
    # the bottom), even on turns where its value ends up unused.
    typed_prompt = st.chat_input(f"Ask a question... [{mode_badge} mode]")
    pending_action = st.session_state.pop("pending_action", None)
    pending_prompt = st.session_state.pop("pending_prompt", None)

    is_summarize = bool(pending_action and pending_action.get("type") == "summarize" and ai_mode)
    if is_summarize:
        prompt = f"📝 Summarize: {pending_action['source']}"
    else:
        prompt = pending_prompt or typed_prompt

    if prompt:
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})

        # Lightweight, offline analysis — runs regardless of AI/KB availability
        sentiment = analyze_sentiment(prompt)
        st.session_state.sentiment_history[sentiment] += 1
        detected_name = extract_name(prompt)
        if detected_name:
            st.session_state.user_name = detected_name

        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate a response
        with st.chat_message("assistant"):
            if is_summarize:
                # Dedicated summarization path: every chunk of one source, not a top-k subset
                try:
                    source_name = pending_action["source"]
                    docs = get_source_chunks(st.session_state.vector_store, source_name)
                    spinner_msg = (
                        f"📝 Summarizing {len(docs)} sections — this may take a moment for long documents..."
                        if len(docs) > SUMMARY_BATCH_SIZE else "📝 Summarizing..."
                    )
                    with st.spinner(spinner_msg):
                        answer = st.write_stream(
                            stream_summary(selected_model, source_name, docs, st.session_state.temperature)
                        )
                    st.session_state.messages.append({"role": "assistant", "content": answer})

                except Exception as e:
                    error_msg = f"❌ Error summarizing: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})

            elif ai_mode and has_kb:
                # AI Mode with a knowledge base: retrieve context, then stream a grounded answer
                try:
                    with st.spinner("🔍 Retrieving relevant context..."):
                        context, source_docs = retrieve_context(st.session_state.vector_store, prompt)

                    history_for_prompt = st.session_state.messages[:-1]  # exclude the current question
                    answer = st.write_stream(
                        stream_llm_answer(
                            selected_model, context, prompt, history_for_prompt,
                            st.session_state.temperature, st.session_state.user_name
                        )
                    )

                    if source_docs:
                        with st.expander("📚 View Sources"):
                            for i, doc in enumerate(source_docs, 1):
                                st.markdown(f"**Source {i}:** _{doc.metadata.get('source', 'unknown')}_")
                                st.text(doc.page_content[:200] + "...")
                                st.markdown("---")

                    st.session_state.messages.append({"role": "assistant", "content": answer})
                    _render_followup_chips(selected_model, prompt, answer)

                except Exception as e:
                    error_msg = f"❌ Error generating response: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})

            elif ai_mode and not has_kb:
                # AI Mode with no knowledge base yet: general chat, no grounding
                try:
                    history_for_prompt = st.session_state.messages[:-1]  # exclude the current question
                    answer = st.write_stream(
                        stream_general_answer(
                            selected_model, prompt, history_for_prompt,
                            st.session_state.temperature, st.session_state.user_name
                        )
                    )
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                    _render_followup_chips(selected_model, prompt, answer)

                except Exception as e:
                    error_msg = f"❌ Error generating response: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})

            elif not ai_mode and has_kb:
                # No-AI Mode with a knowledge base: no LLM available, fall back
                # to semantic search and show the raw matching passages.
                with st.spinner("🔍 Searching..."):
                    try:
                        results = diversified_similarity_search(
                            st.session_state.vector_store, prompt, TOP_K_RETRIEVAL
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
                # No AI and no knowledge base: simple rule-based replies only
                answer = rule_based_reply(prompt, st.session_state.user_name, sentiment)
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})

    # Onboarding info — shown until the knowledge base has at least one source
    if not has_kb:
        st.divider()
        st.markdown("### 🚀 How it works")
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("""
            <div class="rag-step-card">
            <h4>1️⃣ Add Sources</h4>
            <ul>
            <li>Paste website URLs</li>
            <li>Upload PDF files</li>
            <li>Mix as many as you like</li>
            </ul>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div class="rag-step-card">
            <h4>2️⃣ AI Processing</h4>
            <ul>
            <li>Extracts content</li>
            <li>Creates embeddings</li>
            <li>Stores in vector DB</li>
            </ul>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown("""
            <div class="rag-step-card">
            <h4>3️⃣ Chat</h4>
            <ul>
            <li>Ask questions</li>
            <li>Get answers grounded in all your sources</li>
            <li>See which source each answer came from</li>
            </ul>
            </div>
            """, unsafe_allow_html=True)


# ============================================================================
# APPLICATION ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    main()
