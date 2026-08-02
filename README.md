# 🕵️ Local-RAG Web Intel

**MCA Final Year Project**
*A privacy-first AI chatbot that answers questions about your own websites and PDFs — 100% local, no external APIs, no data ever leaves your machine.*

---

## 📋 Overview

Local-RAG Web Intel lets you build a personal knowledge base out of any mix of websites and PDF documents, then chat with it in natural language. Every step of the pipeline — scraping, embedding, vector search, and answer generation — runs entirely on your own computer via [Ollama](https://ollama.ai/). There is no OpenAI/Gemini/Claude API call anywhere in this project: the only network traffic is (a) fetching the URLs *you* give it, and (b) talking to your own local Ollama server.

It's built as a Retrieval-Augmented Generation (RAG) system, but it's also designed to **degrade gracefully** instead of just breaking — if Ollama isn't running, or no documents have been added yet, the chatbot doesn't die: it automatically falls back to semantic search, general chat, or simple rule-based replies, depending on what's actually available.

---

## ✨ Key Features

### Multi-source knowledge base
- Mix any number of **websites** (scraped live via BeautifulSoup4) and **PDF uploads** (via pypdf) into one shared knowledge base
- Re-adding the same URL/PDF **updates** its chunks instead of duplicating them
- Every answer shows exactly which source(s) it came from

### Four chat modes, chosen automatically
| Ollama connected? | Knowledge base? | Mode | Behavior |
|---|---|---|---|
| ✅ | ✅ | 🤖 **AI** | Full RAG — retrieves relevant chunks, streams a grounded, cited answer |
| ✅ | ❌ | 🤖 **AI (general)** | Chats directly with the LLM, no documents needed |
| ❌ | ✅ | 🔍 **Search** | No LLM available — returns the raw matching passages via semantic vector search |
| ❌ | ❌ | ⚙️ **Basic** | No AI, no documents — simple rule-based replies (greetings, thanks, sentiment-aware acknowledgements) |

The app detects Ollama's connection status automatically every run, but you can also **manually force** AI or No-AI mode from the sidebar — handy for demoing the fallback behavior on demand, without actually having to stop Ollama.

### Real token-by-token streaming
Answers stream in as the model generates them (via `ChatOllama.stream()` + Streamlit's `write_stream`), not as one big blob after a wait.

### Sentiment analysis & personalization
- Every message is scored positive/negative/neutral using a local keyword lexicon (whole-word matched — "fun" won't falsely trigger inside "function")
- If you say something like *"my name is Alex"*, the bot remembers and personalizes replies — even in the no-AI rule-based fallback

### Analytics & export
- Live sidebar panel: message count, session duration, and a sentiment breakdown bar
- One-click **Export Chat** — downloads the full conversation + sentiment summary as JSON

### Model & creativity controls
- Pick any model you've pulled into Ollama from a live dropdown
- Adjust the LLM's `temperature` (creativity) with a slider — no code changes needed

---

## 🏗️ Architecture

```
┌──────────────────────────────────────────────────────────────┐
│                      STREAMLIT UI LAYER                      │
│   Sidebar (sources, mode, model, analytics) · Chat interface │
└──────────────────────────┬─────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
┌───────▼──────┐   ┌────────▼─────────┐   ┌─────▼──────────┐
│  INGESTION   │   │   VECTOR STORE   │   │  GENERATION    │
│ BeautifulSoup│   │    ChromaDB      │   │     Ollama     │
│    pypdf     │   │   + FastEmbed    │   │ (any local LLM)│
└──────────────┘   └──────────────────┘   └─────────────────┘
```

**Pipeline:**
1. **Ingestion** — BeautifulSoup4 scrapes website text; pypdf extracts PDF text
2. **Chunking** — `RecursiveCharacterTextSplitter` splits into 1000-char chunks (100-char overlap), tagged with source metadata
3. **Embedding** — FastEmbed (`BAAI/bge-small-en-v1.5`) converts chunks into vectors, CPU-only, no GPU needed
4. **Storage** — ChromaDB persists the vectors to disk in one shared collection per session, isolated per browser session
5. **Retrieval** — a question is embedded the same way, and ChromaDB's similarity search returns the top-3 closest chunks — this is genuine semantic search: a question phrased with completely different words than the source text still matches on *meaning*, not keywords
6. **Generation** — Ollama runs the selected local model; the retrieved chunks + recent chat history are assembled into a grounded prompt and streamed back token-by-token

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| UI Framework | Streamlit |
| LLM Engine | Ollama (any model you pull — llama3, llama3.2, etc.) |
| Orchestration | LangChain (`langchain`, `langchain-community`, `langchain-core`) |
| Vector Database | ChromaDB |
| Embeddings | FastEmbed |
| Web Scraper | BeautifulSoup4 |
| PDF Extraction | pypdf |
| Sentiment/NLP | Local keyword lexicon (no external ML dependency) |

---

## 📦 Installation

### Prerequisites
- Python 3.10+
- [Ollama](https://ollama.ai/download) installed and at least one model pulled (e.g. `ollama pull llama3.2:3b`)

### Setup

```powershell
# 1. Start Ollama
ollama serve

# 2. In another terminal, install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

The app opens at `http://localhost:8501`. If Ollama isn't running yet, that's fine — the app detects this and starts in No-AI/Basic mode automatically; start Ollama anytime and it switches over on the next interaction.

> **Note on `requirements.txt`:** versions are pinned exactly, not with `>=`. LangChain has had breaking API changes across major versions (the 1.x line removed classes this project was built against), so an unpinned install can silently resolve to an incompatible release.

---

## 🚀 Usage

1. **Add sources** — paste a website URL and click "Add Website", and/or upload PDF(s) and click "Add PDF(s)". Add as many as you like; they all merge into one knowledge base.
2. **Chat** — ask questions immediately, even before adding sources (you'll get general AI chat if Ollama's connected, or basic rule-based replies otherwise).
3. **Check sources** — expand "View Sources" under any AI-generated answer to see exactly which chunks it was grounded in.
4. **Watch the mode badge** — shown in both the chat header and the input box's placeholder text, so you always know which of the four modes is currently active.
5. **Export or clear** — download your conversation as JSON, or use "Clear Chat" / "Clear KB" to reset.

---

## 📂 Project Structure

```
ChatBotProject/
├── app.py                # Main application
├── requirements.txt       # Pinned Python dependencies
├── Dockerfile              # Container build (Ollama + Streamlit together)
├── entrypoint.sh           # Container startup script
├── .streamlit/config.toml  # UI theme
└── chroma_db/              # Vector store data (created automatically, gitignored)
```

---

## ⚙️ Configuration

Key constants in `app.py`:

| Constant | Default | Purpose |
|---|---|---|
| `CHUNK_SIZE` / `CHUNK_OVERLAP` | 1000 / 100 | Text splitting granularity |
| `TOP_K_RETRIEVAL` | 3 | Chunks retrieved per question |
| `CHAT_HISTORY_TURNS` | 3 | Prior exchanges included as conversational context |
| `DEFAULT_TEMPERATURE` | 0.7 | Model creativity (also adjustable live via the UI slider) |
| `OLLAMA_MODEL` | `llama3` | Default model if none is picked |
| `EMBEDDING_MODEL` | `BAAI/bge-small-en-v1.5` | FastEmbed model |

---

## 🌐 Deployment

Two options are set up and ready:

- **Free live demo (no hosting, no signup)** — expose your already-running local app via a [Cloudflare Quick Tunnel](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/) (`cloudflared tunnel --url http://localhost:8501`). Your machine stays the server; the tunnel just gives it a temporary public URL. Zero cost, no account needed — but the link only works while your app and the tunnel are both running.
- **Self-hosted, containerized** — `Dockerfile` + `entrypoint.sh` install Ollama and Streamlit into one image and run them together, ready to deploy to any Docker-capable host (a VPS, a home server, etc.) where you control the hardware. Note: at time of writing, Hugging Face Spaces requires a paid PRO subscription to run Docker/Gradio Spaces even on their free hardware tier, so it isn't a free option there — but the same Dockerfile works anywhere Docker does.

---

## 🎓 Academic Context

Built as an MCA final-year project. Beyond the core RAG implementation, it deliberately demonstrates several real engineering concerns beyond "call an API and print the response":

- **Data isolation correctness** — each source is tracked and de-duplicated by metadata rather than blindly re-embedded, avoiding a real class of bug (cross-source data contamination) that plagues naive RAG implementations
- **Graceful degradation** — the four-mode fallback system means a missing dependency (Ollama down, no documents yet) never results in a broken/blocked UI
- **Local-first privacy** — a genuine alternative to cloud-AI tools for use cases where data can't leave the device (the same reason real organizations — healthcare, legal, finance — run local LLMs instead of cloud APIs)

---

## 🔒 Privacy & Security

- No data leaves your machine — scraping targets are the only outbound network calls besides talking to your own local Ollama instance
- No API keys, no cloud storage, no third-party AI services
- User-provided content (source names, filenames) is HTML-escaped before rendering to avoid injection when displaying the knowledge-base chip list

---

## 📄 License

MIT License — free for academic and personal use.

---

## 📚 References

- [LangChain Documentation](https://python.langchain.com/)
- [Ollama Documentation](https://ollama.ai/)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [FastEmbed Documentation](https://qdrant.github.io/fastembed/)
