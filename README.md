# 🤖 Local-RAG Web Intel

**MCA Final Year Project**  
*A fully local AI-powered web intelligence system that allows you to chat with any website using RAG (Retrieval-Augmented Generation)*

---

## 📋 Project Overview

Local-RAG Web Intel is a privacy-first, cost-effective solution for intelligent website analysis. It combines web scraping, vector embeddings, and large language models to enable natural language conversations with website content—all running 100% locally on your Windows machine.

### 🎯 Key Features

- ✅ **100% Local Processing**: No external API calls, complete privacy
- ✅ **ChatGPT-like Interface**: Intuitive Streamlit-based UI
- ✅ **Conversational Memory**: AI remembers context throughout the chat
- ✅ **Fast & Efficient**: CPU-optimized embeddings via FastEmbed
- ✅ **Persistent Storage**: ChromaDB vector database
- ✅ **Robust Error Handling**: Validates URLs and checks Ollama connection

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     STREAMLIT UI LAYER                      │
│          (User Input, Chat Interface, Visualizations)       │
└─────────────────────────┬───────────────────────────────────┘
                          │
┌─────────────────────────▼───────────────────────────────────┐
│                  LANGCHAIN ORCHESTRATION                    │
│              (LCEL - LangChain Expression Language)         │
└─────┬───────────────────┬───────────────────┬───────────────┘
      │                   │                   │
┌─────▼──────┐   ┌────────▼─────────┐   ┌────▼──────────┐
│  SCRAPER   │   │  VECTOR STORE    │   │   LLM ENGINE  │
│BeautifulSoup│   │    ChromaDB      │   │     Ollama    │
│            │   │   + FastEmbed    │   │    (llama3)   │
└────────────┘   └──────────────────┘   └───────────────┘
```

### Pipeline Flow:

1. **Data Ingestion**: BeautifulSoup scrapes HTML content
2. **Text Chunking**: RecursiveCharacterTextSplitter (1000 chars, 100 overlap)
3. **Embedding Generation**: FastEmbed creates vector embeddings
4. **Vector Storage**: ChromaDB stores embeddings persistently
5. **Query Processing**: User questions are embedded and matched
6. **Context Retrieval**: Top-3 relevant chunks retrieved
7. **Answer Generation**: Ollama (llama3) generates contextual responses
8. **Memory Management**: Conversation history maintained via LangChain

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **UI Framework** | Streamlit | Web interface |
| **LLM Engine** | Ollama (llama3) | Local AI model |
| **Orchestration** | LangChain | RAG pipeline |
| **Vector Database** | ChromaDB | Embedding storage |
| **Embeddings** | FastEmbed | CPU-optimized vectors |
| **Web Scraper** | BeautifulSoup4 | HTML parsing |
| **Validation** | Validators | URL validation |

---

## 📦 Installation Guide

### Prerequisites

- **Windows 11** (Windows 10 also compatible)
- **Python 3.10+** ([Download here](https://www.python.org/downloads/))
- **Ollama** ([Download here](https://ollama.ai/download))

### Step 1: Install Ollama

1. Download and install Ollama from [ollama.ai/download](https://ollama.ai/download)
2. Open PowerShell and run:
```powershell
ollama serve
```
3. In another PowerShell window, pull the llama3 model:
```powershell
ollama pull llama3
```

### Step 2: Set Up Python Environment

1. Clone or download this project
2. Open PowerShell in the project directory
3. Create a virtual environment (recommended):
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

---

## 🚀 Usage

### Starting the Application

1. Ensure Ollama is running:
```powershell
ollama serve
```

2. In another terminal, start the Streamlit app:
```powershell
streamlit run app.py
```

3. Your browser will automatically open to `http://localhost:8501`

### Using the Application

1. **Enter a URL**: Paste any website URL in the sidebar
2. **Process Website**: Click "Process Website" button
3. **Wait for Indexing**: A spinner shows progress (scraping → chunking → embedding)
4. **Start Chatting**: Ask questions in the chat input
5. **View Sources**: Expand "View Sources" to see relevant chunks

### Example Questions

- "What is this website about?"
- "Summarize the main topics discussed"
- "What are the key features mentioned?"
- "Explain [specific topic] from this page"

---

## 📂 Project Structure

```
ChatBotProject/
├── app.py                  # Main application (500+ lines)
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── chroma_db/             # Created automatically (vector storage)
```

---

## 🔧 Configuration

You can modify these constants in `app.py`:

```python
CHROMA_DB_PATH = "./chroma_db"          # Vector DB location
CHUNK_SIZE = 1000                       # Characters per chunk
CHUNK_OVERLAP = 100                     # Overlap between chunks
TOP_K_RETRIEVAL = 3                     # Number of chunks to retrieve
OLLAMA_MODEL = "llama3"                 # Ollama model name
EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"  # FastEmbed model
```

---

## 🧪 Testing

### Test URLs (Good for demonstration):

- `https://en.wikipedia.org/wiki/Artificial_intelligence`
- `https://python.langchain.com/docs/get_started/introduction`
- `https://docs.streamlit.io/`

### Common Issues & Solutions:

| Issue | Solution |
|-------|----------|
| "Ollama is not running" | Run `ollama serve` in PowerShell |
| "Model not found" | Run `ollama pull llama3` |
| "Invalid URL" | Ensure URL starts with `http://` or `https://` |
| "Insufficient content" | Try a different URL with more text content |

---

## 🎓 Academic Use

### For Your Project Report:

This project demonstrates:
- **RAG Architecture**: Implementing retrieval-augmented generation
- **Vector Databases**: Using ChromaDB for semantic search
- **Local AI Deployment**: Running LLMs without cloud dependencies
- **Full-Stack Development**: Combining backend AI with frontend UI
- **Real-World Application**: Solving information retrieval challenges

### Key Concepts Covered:
1. Natural Language Processing (NLP)
2. Vector Embeddings & Similarity Search
3. Large Language Models (LLMs)
4. Web Scraping & Data Extraction
5. Conversational AI & Memory Management

---

## 🔒 Privacy & Security

- ✅ **No Data Leakage**: All processing happens locally
- ✅ **No API Keys**: No external services required
- ✅ **No Cloud Storage**: Vectors stored in local ChromaDB
- ✅ **Full Control**: You own all data and models

---

## 📈 Future Enhancements

- [ ] Support for PDF and document upload
- [ ] Multiple website indexing
- [ ] Advanced filtering and search
- [ ] Export chat history
- [ ] Custom prompt templates
- [ ] Model selection (different Ollama models)

---

## 🤝 Contributing

This is an academic project. Feel free to fork and modify for your own learning!

---

## 📄 License

MIT License - Free for academic and personal use

---

## 👨‍💻 Developer

**MCA Final Year Project**  
*Local-RAG Web Intel*  
Developed with ❤️ using Python & AI

---

## 📚 References

- [LangChain Documentation](https://python.langchain.com/)
- [Ollama Documentation](https://ollama.ai/)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [FastEmbed Documentation](https://qdrant.github.io/fastembed/)

---

## 🙏 Acknowledgments

Special thanks to the open-source community for making local AI accessible to everyone!

---

**Happy Coding! 🚀**
