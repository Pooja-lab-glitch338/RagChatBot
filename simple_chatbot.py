"""
═══════════════════════════════════════════════════════════════════════════════
    LOCAL-RAG WEB INTEL - MCA FINAL PROJECT
    Advanced AI-Powered ChatBot with RAG (Retrieval-Augmented Generation)
    
    Features:
    ✓ AI-Powered Responses (Ollama + LLaMA3)
    ✓ RAG System (Chat with Websites)
    ✓ Vector Database (ChromaDB)
    ✓ Sentiment Analysis
    ✓ Personalization & Context Awareness
    ✓ Multi-Page UI
    ✓ Analytics Dashboard
    ✓ Chat Export
═══════════════════════════════════════════════════════════════════════════════
"""

import streamlit as st
import random
import time
import json
from datetime import datetime
import re
import requests
import validators
from pathlib import Path

# AI & RAG imports
try:
    from langchain_community.llms import Ollama
    from langchain_community.embeddings.fastembed import FastEmbedEmbeddings
    from langchain_community.vectorstores import Chroma
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    from bs4 import BeautifulSoup
    AI_AVAILABLE = True
except ImportError as e:
    AI_AVAILABLE = False
    st.error(f"AI libraries not available: {e}")

# ============================================================================
# CONFIGURATION CONSTANTS
# ============================================================================

# AI Model Settings
AVAILABLE_MODELS = ["gemma:2b", "llama3", "mistral", "codellama"]  # Gemma first (fastest)
DEFAULT_MODEL = "gemma:2b"  # Use smaller model for speed
DEFAULT_TEMPERATURE = 0.3  # Lower = faster, more focused responses
CHROMA_DB_PATH = "./chroma_db"

# Text Processing
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200
TOP_K_RETRIEVAL = 3

# Sentiment keywords
POSITIVE_WORDS = ["good", "great", "awesome", "excellent", "amazing", "wonderful", "fantastic", 
                  "happy", "love", "perfect", "brilliant", "nice", "beautiful", "glad", "excited"]
NEGATIVE_WORDS = ["bad", "terrible", "awful", "horrible", "sad", "hate", "angry", "disappointed",
                  "frustrated", "annoying", "poor", "worst", "upset", "worried"]

# Advanced topics
TOPICS = {
    "technology": ["ai", "machine learning", "coding", "programming", "python", "computer", "software", "technology"],
    "personal": ["name", "age", "feeling", "doing", "you", "yourself"],
    "help": ["help", "assist", "support", "guide", "explain"],
    "entertainment": ["joke", "story", "fun", "game", "play"],
}

# ============================================================================
# CHATBOT RESPONSES DATABASE
# ============================================================================

# Predefined responses for common queries
RESPONSES = {
    "hello": [
        "Hello! How can I help you today?",
        "Hi there! What would you like to talk about?",
        "Hey! I'm here to chat with you!",
    ],
    "hi": [
        "Hello! How can I help you today?",
        "Hi there! What would you like to talk about?",
        "Hey! I'm here to chat with you!",
    ],
    "how are you": [
        "I'm doing great, thank you for asking! How about you?",
        "I'm wonderful! Thanks for asking. How are you?",
        "I'm just a chatbot, but I'm functioning perfectly! How are you?",
    ],
    "what is your name": [
        "I'm ChatBot, your friendly AI assistant!",
        "You can call me ChatBot. Nice to meet you!",
        "I'm ChatBot, here to help you!",
    ],
    "bye": [
        "Goodbye! Have a great day!",
        "See you later! Take care!",
        "Bye! Come back anytime!",
    ],
    "thank you": [
        "You're welcome! Happy to help!",
        "No problem! Anytime!",
        "Glad I could help!",
    ],
    "thanks": [
        "You're welcome! Happy to help!",
        "No problem! Anytime!",
        "Glad I could help!",
    ],
    "help": [
        "I can chat with you about various topics! Try asking me:\n- How are you?\n- What is your name?\n- Tell me a joke\n- What can you do?",
        "I'm here to chat! Ask me anything, tell me about your day, or just say hello!",
    ],
    "joke": [
        "Why don't programmers like nature? It has too many bugs! 🐛",
        "Why do Java developers wear glasses? Because they don't C#! 😄",
        "What's a programmer's favorite hangout place? Foo Bar! 🍺",
        "Why did the Python programmer not respond to the text message? He was stuck in a loop! 🔄",
    ],
    "what can you do": [
        "I can chat with you, tell jokes, answer basic questions, and keep you company!",
        "I'm a simple chatbot that can have conversations, share jokes, and help answer basic questions!",
    ],
    "tell me about yourself": [
        "I'm ChatBot - a conversational AI built with Python and Streamlit. I love chatting with people!",
        "I'm a friendly chatbot designed to have engaging conversations with you!",
    ],
    "what time": [
        f"The current time is {datetime.now().strftime('%I:%M %p')}",
    ],
    "what day": [
        f"Today is {datetime.now().strftime('%A, %B %d, %Y')}",
    ],
    "python": [
        "Python is an amazing programming language! It's versatile, readable, and has a huge community.",
        "I love Python! It's the language I'm built with. Great for AI, web development, and more!",
    ],
    "ai": [
        "AI is fascinating! It's transforming how we interact with technology every day.",
        "Artificial Intelligence is the future! I'm a small example of conversational AI.",
    ],
    "smart": [
        "Thank you! I try my best to be helpful and engaging!",
        "That's kind of you to say! I'm always learning from our conversations.",
    ],
}

# Default responses when no match is found
DEFAULT_RESPONSES = [
    "That's interesting! Tell me more.",
    "I see. Can you elaborate on that?",
    "Hmm, I'm not sure I understand completely, but I'm here to chat!",
    "That's a good point. What else would you like to discuss?",
    "I'm still learning! Could you ask me something else?",
    "Interesting! I don't have a specific answer for that, but I'm happy to keep chatting!",
]

# ============================================================================
# AI & RAG FUNCTIONS
# ============================================================================

def check_ollama_status() -> bool:
    """Check if Ollama is running and accessible."""
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=3)
        return response.status_code == 200
    except:
        return False


def initialize_ollama(model: str = DEFAULT_MODEL, temperature: float = DEFAULT_TEMPERATURE):
    """Initialize Ollama LLM."""
    if not AI_AVAILABLE:
        return None
    try:
        llm = Ollama(
            model=model,
            temperature=temperature,
            base_url="http://localhost:11434"
        )
        return llm
    except Exception as e:
        st.error(f"Failed to initialize Ollama: {e}")
        return None


def get_ai_response(llm, prompt: str, context: str = "") -> str:
    """Get response from AI model."""
    try:
        if context:
            full_prompt = f"Context: {context}\n\nUser: {prompt}\n\nAssistant:"
        else:
            full_prompt = prompt
        
        response = llm.invoke(full_prompt)
        return response
    except Exception as e:
        return f"AI Error: {str(e)}"


def scrape_website(url: str) -> str:
    """Scrape content from a website."""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'lxml')
        
        # Remove unwanted elements
        for element in soup(["script", "style", "nav", "footer", "header", "aside"]):
            element.decompose()
        
        # Extract text
        text = soup.get_text(separator=' ', strip=True)
        
        # Clean whitespace
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        if len(text) < 100:
            raise Exception("Insufficient content extracted")
        
        return text
    except Exception as e:
        raise Exception(f"Scraping failed: {str(e)}")


def create_vector_store(text: str, url: str):
    """Create ChromaDB vector store from text."""
    try:
        # Split text into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            length_function=len,
        )
        chunks = text_splitter.split_text(text)
        
        # Create embeddings
        embeddings = FastEmbedEmbeddings()
        
        # Create vector store
        vector_store = Chroma.from_texts(
            texts=chunks,
            embedding=embeddings,
            persist_directory=CHROMA_DB_PATH,
            metadatas=[{"source": url, "chunk": i} for i in range(len(chunks))]
        )
        
        return vector_store, len(chunks)
    except Exception as e:
        raise Exception(f"Vector store creation failed: {str(e)}")


def query_rag_system(vector_store, llm, question: str) -> tuple:
    """Query the RAG system and get response with sources."""
    try:
        # Retrieve relevant documents
        retriever = vector_store.as_retriever(search_kwargs={"k": TOP_K_RETRIEVAL})
        docs = retriever.get_relevant_documents(question)
        
        # Build context from retrieved documents
        context = "\n\n".join([doc.page_content for doc in docs])
        
        # Generate response
        prompt = f"""Based on the following context, answer the question. If the answer is not in the context, say so.

Context:
{context}

Question: {question}

Answer:"""
        
        response = llm.invoke(prompt)
        
        return response, docs
    except Exception as e:
        return f"RAG Error: {str(e)}", []


# ============================================================================
# CHATBOT LOGIC
# ============================================================================

def analyze_sentiment(text: str) -> str:
    """Analyze the sentiment of user input."""
    text_lower = text.lower()
    positive_count = sum(1 for word in POSITIVE_WORDS if word in text_lower)
    negative_count = sum(1 for word in NEGATIVE_WORDS if word in text_lower)
    
    if positive_count > negative_count:
        return "positive"
    elif negative_count > positive_count:
        return "negative"
    else:
        return "neutral"


def detect_topic(text: str) -> str:
    """Detect the topic of conversation."""
    text_lower = text.lower()
    for topic, keywords in TOPICS.items():
        if any(keyword in text_lower for keyword in keywords):
            return topic
    return "general"


def extract_name(text: str) -> str:
    """Try to extract a name from user input."""
    patterns = [
        r"i am ([A-Z][a-z]+)",
        r"my name is ([A-Z][a-z]+)",
        r"call me ([A-Z][a-z]+)",
        r"i'm ([A-Z][a-z]+)",
    ]
    
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(1)
    return None


def get_bot_response(user_input: str) -> str:
    """
    Generate a response based on user input with context awareness.
    
    Args:
        user_input (str): The user's message
        
    Returns:
        str: The bot's response
    """
    # Convert to lowercase for matching
    user_input_lower = user_input.lower().strip()
    
    # Check if user is introducing themselves
    name = extract_name(user_input)
    if name:
        st.session_state.user_name = name
        return f"Nice to meet you, {name}! 👋 I'll remember your name. How can I help you today?"
    
    # Analyze sentiment and topic
    sentiment = analyze_sentiment(user_input)
    topic = detect_topic(user_input)
    
    # Update sentiment history
    if sentiment in st.session_state.sentiment_history:
        st.session_state.sentiment_history[sentiment] += 1
    
    # Check for exact or partial matches
    for keyword, responses in RESPONSES.items():
        if keyword in user_input_lower:
            response = random.choice(responses)
            # Personalize if we know the user's name
            if st.session_state.user_name and random.random() > 0.7:
                response = f"{st.session_state.user_name}, {response.lower() if response[0].isupper() else response}"
            return response
    
    # Return sentiment-aware responses
    if sentiment == "positive":
        return random.choice([
            "That's great to hear! Tell me more! 😊",
            "I love your enthusiasm! What else is on your mind? ✨",
            "Wonderful! I'm enjoying our conversation! 🌟",
        ])
    elif sentiment == "negative":
        return random.choice([
            "I understand. Would you like to talk about it? 💭",
            "I'm here to help. What's bothering you? 🤝",
            "I'm sorry to hear that. How can I assist? 💙",
        ])
    else:
        return random.choice(DEFAULT_RESPONSES)


# ============================================================================
# STREAMLIT UI
# ============================================================================

def initialize_session_state():
    """Initialize Streamlit session state variables."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "message_count" not in st.session_state:
        st.session_state.message_count = 0
    if "user_name" not in st.session_state:
        st.session_state.user_name = None
    if "conversation_start" not in st.session_state:
        st.session_state.conversation_start = datetime.now()
    if "sentiment_history" not in st.session_state:
        st.session_state.sentiment_history = {"positive": 0, "negative": 0, "neutral": 0}
    
    # AI-related session state
    if "ai_mode" not in st.session_state:
        st.session_state.ai_mode = False  # Start with rule-based
    if "selected_model" not in st.session_state:
        st.session_state.selected_model = DEFAULT_MODEL
    if "temperature" not in st.session_state:
        st.session_state.temperature = DEFAULT_TEMPERATURE
    if "llm" not in st.session_state:
        st.session_state.llm = None
    
    # RAG-related session state
    if "rag_mode" not in st.session_state:
        st.session_state.rag_mode = False
    if "vector_store" not in st.session_state:
        st.session_state.vector_store = None
    if "indexed_url" not in st.session_state:
        st.session_state.indexed_url = None
    if "indexed_chunks" not in st.session_state:
        st.session_state.indexed_chunks = 0


def main():
    """Main application entry point."""
    
    # Page configuration
    st.set_page_config(
        page_title="Advanced ChatBot",
        page_icon="🤖",
        layout="centered",
        initial_sidebar_state="expanded"
    )
    
    initialize_session_state()
    
    # Custom CSS for better styling
    st.markdown("""
        <style>
        .main-header {
            text-align: center;
            padding: 20px;
            background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 10px;
            margin-bottom: 20px;
        }
        .stats-box {
            background-color: #f0f2f6;
            padding: 15px;
            border-radius: 10px;
            margin: 10px 0;
        }
        </style>
    """, unsafe_allow_html=True)
    
    # Header
    st.markdown("""
        <div class="main-header">
            <h1>🤖 Advanced ChatBot</h1>
            <p>Intelligent • Context-Aware • Personalized</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ ChatBot Settings")
        
        # User greeting
        if st.session_state.user_name:
            st.success(f"👤 Hello, **{st.session_state.user_name}**!")
        else:
            st.info("💡 **Tip:** Tell me your name!")
        
        st.markdown("---")
        
        # AI Mode Toggle
        st.subheader("🤖 AI Settings")
        
        ollama_status = check_ollama_status()
        if ollama_status:
            st.success("✅ Ollama Connected")
        else:
            st.error("⚠️ Ollama Not Running")
            st.markdown("""
            **Start Ollama:**
            1. Open PowerShell
            2. Run: `ollama serve`
            """)
        
        if ollama_status and AI_AVAILABLE:
            ai_mode = st.checkbox(
                "Enable AI Mode",
                value=st.session_state.ai_mode,
                help="Use real AI (Ollama) instead of rule-based responses"
            )
            st.session_state.ai_mode = ai_mode
            
            if ai_mode:
                # Model selection
                selected_model = st.selectbox(
                    "AI Model",
                    AVAILABLE_MODELS,
                    index=AVAILABLE_MODELS.index(st.session_state.selected_model)
                )
                st.session_state.selected_model = selected_model
                
                # Temperature slider
                temperature = st.slider(
                    "Creativity",
                    min_value=0.0,
                    max_value=1.0,
                    value=st.session_state.temperature,
                    step=0.1,
                    help="Lower = more focused, Higher = more creative"
                )
                st.session_state.temperature = temperature
                
                # Initialize LLM if needed
                if st.session_state.llm is None or \
                   st.session_state.selected_model != selected_model or \
                   st.session_state.temperature != temperature:
                    with st.spinner("Initializing AI..."):
                        st.session_state.llm = initialize_ollama(selected_model, temperature)
                
                if st.session_state.llm:
                    st.success(f"🧠 AI Ready: {selected_model}")
        
        st.markdown("---")
        
        # RAG Mode (Website Chat)
        st.subheader("🌐 Chat with Website")
        
        if ollama_status and AI_AVAILABLE:
            url_input = st.text_input(
                "Enter URL",
                placeholder="https://example.com",
                help="Scrape website and chat with its content"
            )
            
            if st.button("� Index Website", use_container_width=True):
                if not url_input:
                    st.error("Please enter a URL")
                elif not validators.url(url_input):
                    st.error("Invalid URL format")
                else:
                    with st.spinner("Processing website..."):
                        try:
                            # Scrape website
                            st.info("📄 Scraping content...")
                            text = scrape_website(url_input)
                            
                            # Create vector store
                            st.info("🔄 Creating embeddings...")
                            vector_store, num_chunks = create_vector_store(text, url_input)
                            
                            # Update session state
                            st.session_state.vector_store = vector_store
                            st.session_state.indexed_url = url_input
                            st.session_state.indexed_chunks = num_chunks
                            st.session_state.rag_mode = True
                            
                            # Initialize LLM if not already
                            if st.session_state.llm is None:
                                st.session_state.llm = initialize_ollama()
                            
                            st.success(f"✅ Indexed {num_chunks} chunks from website!")
                            st.balloons()
                        except Exception as e:
                            st.error(f"❌ Error: {str(e)}")
            
            if st.session_state.rag_mode and st.session_state.indexed_url:
                st.success(f"📑 Active: {st.session_state.indexed_url[:50]}...")
                st.caption(f"Chunks: {st.session_state.indexed_chunks}")
                
                if st.button("🗑️ Clear Index", use_container_width=True):
                    st.session_state.vector_store = None
                    st.session_state.indexed_url = None
                    st.session_state.indexed_chunks = 0
                    st.session_state.rag_mode = False
                    st.rerun()
        else:
            st.warning("⚠️ AI mode required for RAG")
        
        st.markdown("---")
        
        # Feature list
        st.subheader("✨ Features")
        st.markdown("""
        **Capabilities:**
        - 🧠 **Sentiment Analysis**
        - 🎯 **Topic Detection**
        - 👤 **Personalization**
        - 📊 **Analytics**
        - Have friendly conversations
        - Tell jokes
        - Answer questions
        
        ---
        
        **Try asking me:**
        - *Hi! My name is Alex*
        - *How are you?*
        - *Tell me a joke*
        - *What time is it?*
        - *I love Python!*
        - *Talk about AI*
        """)
        
        st.markdown("---")
        
        # Statistics
        st.subheader("📊 Analytics")
        
        # Calculate conversation duration
        duration = datetime.now() - st.session_state.conversation_start
        minutes = int(duration.total_seconds() / 60)
        
        # Calculate sentiment percentages
        total_sentiments = sum(st.session_state.sentiment_history.values())
        if total_sentiments > 0:
            positive_pct = (st.session_state.sentiment_history["positive"] / total_sentiments) * 100
            negative_pct = (st.session_state.sentiment_history["negative"] / total_sentiments) * 100
            neutral_pct = (st.session_state.sentiment_history["neutral"] / total_sentiments) * 100
        else:
            positive_pct = negative_pct = neutral_pct = 0
        
        st.markdown(f"""
        <div class="stats-box">
            <b>💬 Messages:</b> {st.session_state.message_count}<br>
            <b>⏱️ Duration:</b> {minutes} min<br>
            <b>😊 Positive:</b> {positive_pct:.0f}%<br>
            <b>😐 Neutral:</b> {neutral_pct:.0f}%<br>
            <b>😔 Negative:</b> {negative_pct:.0f}%<br>
            <b>✅ Status:</b> Active
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Action buttons
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🗑️ Clear", use_container_width=True):
                st.session_state.messages = []
                st.session_state.message_count = 0
                st.session_state.user_name = None
                st.session_state.conversation_start = datetime.now()
                st.session_state.sentiment_history = {"positive": 0, "negative": 0, "neutral": 0}
                st.rerun()
        
        with col2:
            if st.session_state.messages:
                chat_export = {
                    "user": st.session_state.user_name,
                    "start_time": st.session_state.conversation_start.isoformat(),
                    "messages": st.session_state.messages,
                    "sentiment_summary": st.session_state.sentiment_history
                }
                st.download_button(
                    label="💾 Export",
                    data=json.dumps(chat_export, indent=2),
                    file_name=f"chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json",
                    use_container_width=True
                )
        
        st.markdown("---")
        
        # Project info
        st.markdown("""
        **� Advanced Features**  
        *Enhanced ChatBot System*
        
        **Tech Stack:**
        - 🐍 Python
        - 🎨 Streamlit
        - 💡 Rule-based NLP
        """)
    
    # Display welcome message if no messages yet
    if len(st.session_state.messages) == 0:
        with st.chat_message("assistant", avatar="🤖"):
            st.markdown("""
            👋 **Hello! I'm Advanced ChatBot!**
            
            I'm not just any chatbot - I can:
            - 🎯 Understand the **context** of our conversation
            - 😊 Detect your **emotions** and respond accordingly
            - 👤 Remember your **name** and personalize responses
            - 📊 Track conversation **analytics**
            - 💾 Let you **export** our chat history
            
            **Let's start!** Try introducing yourself or ask me anything! 👇
            """)
    
    # Display chat history
    for message in st.session_state.messages:
        avatar = "👤" if message["role"] == "user" else "🤖"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.session_state.message_count += 1
        
        # Display user message
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)
        
        # Generate and display bot response
        with st.chat_message("assistant", avatar="🤖"):
            # Show typing indicator
            with st.spinner("🤔 Thinking..."):
                # Decide which mode to use
                if st.session_state.rag_mode and st.session_state.vector_store and st.session_state.llm:
                    # RAG Mode: Query vector database
                    try:
                        response, sources = query_rag_system(
                            st.session_state.vector_store,
                            st.session_state.llm,
                            prompt
                        )
                        st.markdown(response)
                        
                        # Show sources
                        if sources:
                            with st.expander("📚 View Sources"):
                                for i, doc in enumerate(sources, 1):
                                    st.markdown(f"**Source {i}:**")
                                    st.caption(doc.page_content[:300] + "...")
                                    st.markdown("---")
                    except Exception as e:
                        response = f"RAG Error: {str(e)}"
                        st.error(response)
                
                elif st.session_state.ai_mode and st.session_state.llm:
                    # AI Mode: Use Ollama (faster with minimal context)
                    try:
                        # Only include last 2 messages for speed
                        if len(st.session_state.messages) > 2:
                            context = "\n".join([
                                f"{m['role']}: {m['content']}" 
                                for m in st.session_state.messages[-2:]
                            ])
                        else:
                            context = ""
                        
                        response = get_ai_response(st.session_state.llm, prompt, context)
                        st.markdown(response)
                    except Exception as e:
                        response = f"AI Error: {str(e)}"
                        st.error(response)
                
                else:
                    # Rule-based Mode: Use original logic
                    response = get_bot_response(prompt)
                    st.markdown(response)
        
        # Add bot response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
        st.session_state.message_count += 1
        
        # Rerun to update the UI
        st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("""
        <div style='text-align: center; color: #666; padding: 20px;'>
            <small>🚀 Advanced ChatBot v2.0 | Built with ❤️ using Python & Streamlit | 2026</small>
        </div>
    """, unsafe_allow_html=True)


# ============================================================================
# APPLICATION ENTRY POINT
# ============================================================================

if __name__ == "__main__":
    main()
