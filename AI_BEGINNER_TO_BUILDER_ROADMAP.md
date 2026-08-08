# AI Beginner-to-Builder Roadmap

## Goal

Follow this roadmap from beginner level to building useful AI applications such as chatbots, document question-answering systems, RAG applications, and local AI tools.

The roadmap is designed around the concepts used in the **Local-RAG Web Intel** project, but the order starts with the foundations a beginner needs first.

---

## How to Follow This Roadmap

- Study one phase at a time.
- Write code every day, even if it is only 30 minutes.
- Build a small project before moving to the next phase.
- Do not try to memorize every library. Understand what problem each library solves.
- Keep all projects in GitHub.
- Explain every project in your own words.
- Use AI assistants for guidance, but type and test the code yourself.

Recommended pace: **6 to 9 months at 5 to 8 hours per week**.

---

# Phase 0: Computer and Development Basics

**Duration:** 1 week

## Learn

- Files and folders
- Command prompt or PowerShell
- Installing software
- Environment variables
- Basic Git concepts
- How websites and URLs work
- Basic client-server concepts

## Practice

Run these commands:

```powershell
python --version
git --version
cd .
dir
mkdir practice
```

## Mini Project

Create a folder containing a text file, a Python file, and a README file. Initialize it as a Git repository.

## You are ready to continue when

You can open a terminal, navigate to a folder, run a Python file, and explain what a repository is.

---

# Phase 1: Python Programming

**Duration:** 3 to 5 weeks

## Learn

- Variables and data types
- Strings, lists, tuples, sets, and dictionaries
- Conditions and loops
- Functions and return values
- File reading and writing
- Exceptions and error handling
- Modules and imports
- Object-oriented programming basics
- List comprehensions
- Regular expressions
- JSON
- Type hints
- Virtual environments
- Installing packages with pip

## Practice Projects

1. Calculator
2. Number guessing game
3. To-do list saved in JSON
4. Contact book
5. Expense tracker
6. Text file word counter
7. Command-line chatbot using rules

## Important Commands

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install requests
pip freeze > requirements.txt
python app.py
```

## Connection to This Project

The current chatbot uses functions, dictionaries, lists, JSON, regular expressions, exceptions, generators, type hints, and third-party Python packages.

## You are ready to continue when

You can write a small Python program without copying every line from a tutorial, handle errors, read documentation, and install a package inside a virtual environment.

---

# Phase 2: Git, GitHub, and VS Code

**Duration:** 1 week

## Learn

- Git repository
- Commit
- Branch
- Push and pull
- `.gitignore`
- README files
- GitHub repositories
- VS Code workspace
- Python interpreter selection
- Pylance and IntelliSense
- Breakpoints and debugging
- Integrated terminal

## Essential Commands

```powershell
git init
git status
git add .
git commit -m "Initial commit"
git branch
git log
git remote -v
git push
```

## Mini Project

Upload one Python project to GitHub with a README, requirements file, and `.gitignore`.

## Connection to This Project

This project uses GitHub for source control, `requirements.txt` for dependencies, VS Code for development, and `.gitignore` to exclude generated data such as the ChromaDB directory.

## You are ready to continue when

You can create a repository, commit changes, push code, create a branch, and debug a Python program in VS Code.

---

# Phase 3: Web and Data Handling with Python

**Duration:** 2 to 3 weeks

## Learn

- HTTP requests
- GET and POST requests
- Status codes
- HTML basics
- JSON APIs
- HTML parsing
- File uploads
- CSV and PDF basics
- Timeouts and retries
- Input validation

## Libraries

- `requests`
- `BeautifulSoup4`
- `pypdf`
- `json`
- `pandas`

## Mini Projects

1. Weather API reader
2. News headline scraper
3. Website text extractor
4. PDF text extractor
5. CSV data analyzer

## Connection to This Project

BeautifulSoup4 extracts website text, requests downloads pages, and pypdf extracts PDF text before the content enters the RAG pipeline.

## Important Safety Rules

- Validate URLs.
- Use request timeouts.
- Respect website terms and robots.txt.
- Limit crawl size.
- Validate uploaded files.
- Limit file size.
- Do not expose private data through a public tunnel.

---

# Phase 4: Mathematics and Data Concepts for AI

**Duration:** 2 to 3 weeks, studied alongside programming

## Learn

- Mean and average
- Percentages and probability
- Variables and functions
- Vectors
- Matrices
- Dot product
- Distance between points
- Similarity
- Basic statistics
- Graphs and visualization

## Important AI Concepts

### Vector

A list of numbers representing data or meaning.

### Dot Product

A mathematical operation used to compare vectors.

### Cosine Similarity

A method for comparing the direction of two vectors. It is commonly used to compare text embeddings.

### Distance

A measure of how different two vectors are.

## Mini Project

Create a Python program that represents sentences as simple vectors and compares their similarity.

## Connection to This Project

Embeddings are vectors, and ChromaDB uses vector similarity to retrieve relevant document chunks.

## You are ready to continue when

You can explain what a vector is, why similarity is useful, and why a document and a question must use compatible embeddings.

---

# Phase 5: Machine Learning Fundamentals

**Duration:** 4 to 6 weeks

## Learn

- What machine learning is
- Supervised learning
- Unsupervised learning
- Classification
- Regression
- Clustering
- Training data and test data
- Features and labels
- Overfitting and underfitting
- Accuracy, precision, recall, and F1 score
- Data preprocessing
- Model evaluation

## Libraries

- `numpy`
- `pandas`
- `matplotlib`
- `scikit-learn`

## Mini Projects

1. House price prediction
2. Iris flower classification
3. Spam message classification
4. Customer clustering
5. Sentiment classifier

## Important Understanding

The current project does not train a machine-learning model. It uses pretrained embedding and language models. Understanding traditional machine learning helps explain how AI systems are evaluated.

## You are ready to continue when

You can explain training versus testing, classification versus regression, and why a model may perform well on training data but poorly on new data.

---

# Phase 6: Natural Language Processing

**Duration:** 3 to 4 weeks

## Learn

- Text cleaning
- Tokenization
- Stop words
- Stemming and lemmatization
- N-grams
- Bag-of-words
- TF-IDF
- Text classification
- Sentiment analysis
- Semantic similarity
- Language model basics

## Mini Projects

1. Keyword-based sentiment analyzer
2. Text similarity checker
3. News topic classifier
4. Review sentiment analyzer
5. FAQ keyword matcher

## Connection to This Project

The project uses text cleaning, semantic similarity, sentiment analysis, regular expressions, and language-model prompting.

## You are ready to continue when

You can explain how raw text is converted into a form that a computer can process and why meaning-based representations are useful.

---

# Phase 7: Neural Networks and Deep Learning

**Duration:** 4 to 6 weeks

## Learn

- Neurons and layers
- Weights and biases
- Activation functions
- Loss functions
- Gradient descent
- Backpropagation
- Epochs and batches
- Training and validation
- Transformers at a high level
- Attention mechanism at a high level

## Library

- `PyTorch` or `TensorFlow`

## Mini Projects

1. Digit classifier using MNIST
2. Simple image classifier
3. Neural-network text classifier
4. Basic sequence prediction model

## Important Understanding

You do not need to train Llama from scratch to build AI applications. You need to understand what a pretrained model does, how it receives input, and how it produces output.

---

# Phase 8: Large Language Models

**Duration:** 2 to 4 weeks

## Learn

- What an LLM is
- Tokens
- Context window
- Prompt
- System message
- User message
- Assistant message
- Temperature
- Top-p
- Hallucination
- Model size
- Quantization
- Local versus cloud models
- Llama, Gemma, Mistral, and other model families

## Practice

Use a model through a simple interface and test:

- Different temperatures
- Different prompts
- Short and long context
- Questions with missing information
- Instructions that restrict the answer to supplied context

## Connection to This Project

The project uses a local Llama model through Ollama. It sends system instructions, recent conversation history, and retrieved document context to the model.

## You are ready to continue when

You can explain the difference between a model and a model runtime, what temperature means, why context windows matter, and what hallucination is.

---

# Phase 9: Ollama and Local AI

**Duration:** 1 week

## Learn

- Installing Ollama
- Starting the Ollama server
- Pulling models
- Running models
- Listing models
- Local API concepts
- Model storage
- CPU versus GPU inference
- Quantized models

## Commands

```powershell
ollama serve
ollama pull llama3.2:3b
ollama list
ollama run llama3.2:3b
```

## Mini Project

Create a Python program that sends a question to a local Ollama model and prints the response.

## Connection to This Project

`ChatOllama` connects LangChain to the local Ollama server. The application checks the `/api/tags` endpoint to detect available models.

## You are ready to continue when

You can start Ollama, download a model, test it, explain the local API, and troubleshoot when the server is not running.

---

# Phase 10: Embeddings and Vector Databases

**Duration:** 2 to 3 weeks

## Learn

- Embedding models
- Document embeddings
- Query embeddings
- Vector storage
- Similarity search
- Nearest-neighbor search
- Metadata filtering
- Persistent storage
- Collections
- Indexes

## Libraries

- `fastembed`
- `chromadb`
- LangChain vector-store integrations

## Mini Project

Create a semantic search application that:

1. Reads several text files.
2. Splits them into chunks.
3. Creates embeddings.
4. Stores them in ChromaDB.
5. Retrieves the most relevant chunks for a question.
6. Displays the source filename.

## Connection to This Project

This is the storage and retrieval foundation of Local-RAG Web Intel.

## You are ready to continue when

You can explain why documents are chunked, why queries use embeddings, how similarity search works, and why metadata is needed.

---

# Phase 11: Build Your First RAG Application

**Duration:** 2 to 4 weeks

## Build in This Order

### Project 1: Text-file RAG

Search and answer questions from `.txt` files.

### Project 2: PDF RAG

Extract text from PDFs and retrieve relevant sections.

### Project 3: Website RAG

Scrape a website, clean its text, and build a searchable knowledge base.

### Project 4: Local chatbot RAG

Send retrieved chunks to Ollama and generate answers.

### Project 5: Multi-source RAG

Combine websites and PDFs in one knowledge base.

### Project 6: Production-style RAG

Add source citations, duplicate detection, deletion, summaries, feedback, logging, and error handling.

## RAG Pipeline to Memorize

```text
Source
  -> Extract text
  -> Clean text
  -> Split into chunks
  -> Generate embeddings
  -> Store in vector database
  -> Embed user question
  -> Retrieve similar chunks
  -> Build grounded prompt
  -> Generate answer
  -> Show answer and sources
```

## Connection to This Project

Local-RAG Web Intel is a multi-source RAG application with local embeddings, ChromaDB, Ollama, source tracking, streaming, summaries, and fallback modes.

---

# Phase 12: LangChain

**Duration:** 1 to 2 weeks

## Learn

- LangChain Documents
- Text splitters
- Embedding integrations
- Vector-store integrations
- Retrievers
- Prompt templates
- Chat messages
- Chains and workflows
- Streaming
- Conversation history

## Important Concepts

- `Document`: content plus metadata.
- `HumanMessage`: user input.
- `AIMessage`: assistant output.
- `SystemMessage`: model behavior instructions.
- Retriever: component that returns relevant documents.
- Chain: connected sequence of processing steps.

## Practice

Rebuild the same small RAG application first without LangChain, then with LangChain. This will show what LangChain simplifies.

## You are ready to continue when

You can explain what each LangChain component does and can debug a version mismatch or import error.

---

# Phase 13: Build AI Interfaces with Streamlit

**Duration:** 1 to 2 weeks

## Learn

- Page configuration
- Text input
- Buttons
- Select boxes
- Sliders
- File upload
- Sidebar
- Chat input
- Chat messages
- Session state
- Streaming output
- Error messages
- Download buttons
- Caching

## Mini Project

Convert your command-line RAG application into a Streamlit application.

## Connection to This Project

Streamlit provides the complete chat interface, sidebar, source controls, mode selection, model selection, temperature control, analytics, and export features.

## You are ready to continue when

You understand that Streamlit reruns the script after interactions and can use `st.session_state` to preserve application data.

---

# Phase 14: AI Application Engineering

**Duration:** 3 to 5 weeks

## Learn

- Input validation
- Error handling
- Logging
- Configuration management
- Dependency pinning
- Testing
- Caching
- Rate limiting
- Authentication
- Authorization
- Data privacy
- Prompt injection defense
- File safety
- Monitoring

## Add These Features to Your RAG App

- Duplicate-source replacement
- Delete-source option
- Source citations
- Page-number metadata
- Upload size limits
- URL validation
- Timeout and retry logic
- Authentication
- User-specific collections
- Conversation export
- Automated tests

## Connection to This Project

These are the engineering concerns that make the project more than a simple model demo.

---

# Phase 15: Docker and Deployment

**Duration:** 1 to 2 weeks

## Learn

- Dockerfile
- Images and containers
- Ports
- Environment variables
- Volumes
- Non-root containers
- Entrypoints
- Health checks
- Persistent storage
- Cloud deployment

## Practice

Containerize a small Streamlit application, then containerize your RAG application.

## Connection to This Project

The project contains a Dockerfile and entrypoint script for packaging Python, Streamlit, Ollama, and the model environment.

## Security Reminder

Do not publicly expose private documents without authentication, authorization, HTTPS, and careful data-protection controls.

---

# Phase 16: Evaluation and Improvement

**Duration:** Ongoing

## Evaluate Retrieval

- Precision: how many retrieved chunks are relevant?
- Recall: how many relevant chunks were found?
- Source correctness: does the answer cite the correct source?
- Context coverage: does the context contain the required fact?

## Evaluate Answers

- Correctness
- Relevance
- Completeness
- Clarity
- Grounding
- Citation accuracy
- Refusal when information is missing

## Create an Evaluation Dataset

Make a spreadsheet containing:

- Question
- Expected answer
- Expected source
- Retrieved chunks
- Actual answer
- Correct or incorrect result
- Notes

## Improve Systematically

Change one thing at a time:

1. Chunk size
2. Chunk overlap
3. Embedding model
4. Top-k value
5. Prompt instructions
6. LLM model
7. Retrieval strategy

Then compare the results.

---

# Suggested Project Sequence

## Beginner Projects

1. Python command-line chatbot
2. Rule-based FAQ bot
3. Sentiment analyzer
4. Website text extractor
5. PDF text extractor
6. Streamlit calculator
7. Streamlit file viewer

## Intermediate Projects

8. Semantic search over text files
9. PDF question-answering system
10. Website question-answering system
11. Ollama chat application
12. ChromaDB document search
13. LangChain RAG chatbot

## Advanced Projects

14. Multi-user RAG platform
15. Voice-enabled RAG assistant
16. OCR-based document chatbot
17. Multilingual RAG system
18. Hybrid search and reranking system
19. Secure enterprise knowledge assistant
20. RAG evaluation dashboard

---

# Weekly Study Routine

## Five-Day Routine

### Day 1: Learn

Study one concept and write a short explanation in your own words.

### Day 2: Practice

Write small examples without copying a complete project.

### Day 3: Build

Add the concept to a mini project.

### Day 4: Debug

Intentionally test invalid input and fix errors.

### Day 5: Explain

Write a README and explain the project as if an examiner asked about it.

## Every Week

- Make at least one Git commit.
- Read official documentation for one library.
- Complete one small coding task.
- Review previous concepts.
- Record what confused you and what you learned.

---

# What to Learn First This Week

1. Python variables, lists, dictionaries, conditions, loops, and functions.
2. File reading and writing.
3. Exceptions and JSON.
4. Virtual environments and pip.
5. Git basics.
6. A simple rule-based chatbot.
7. A simple website text extractor.

Do not begin with LangChain or RAG until you can comfortably write and debug small Python programs.

---

# How the Current Project Fits the Roadmap

| Current project feature | Roadmap concept |
|---|---|
| Python functions and dictionaries | Phase 1 |
| GitHub and requirements.txt | Phase 2 |
| BeautifulSoup website scraping | Phase 3 |
| pypdf document extraction | Phase 3 |
| NumPy vectors and PCA | Phase 4 |
| Sentiment lexicon | Phase 6 |
| Llama language model | Phase 8 |
| Ollama local runtime | Phase 9 |
| FastEmbed embeddings | Phase 10 |
| ChromaDB vector storage | Phase 10 |
| LangChain integration | Phase 12 |
| Streamlit interface | Phase 13 |
| Error handling and privacy | Phase 14 |
| Dockerfile and deployment | Phase 15 |
| Retrieval and answer testing | Phase 16 |

---

# Final Learning Milestones

## Beginner

You can write Python programs, install packages, use Git, and build a basic Streamlit application.

## Early AI Builder

You understand text processing, sentiment analysis, embeddings, vector similarity, and local language models.

## RAG Builder

You can load documents, chunk them, embed them, store them in ChromaDB, retrieve relevant chunks, and send them to an LLM.

## AI Application Developer

You can build a usable interface, handle errors, add citations, test retrieval, protect user data, and deploy the application.

## Advanced Builder

You can support multiple users, add authentication, use hybrid retrieval, evaluate answer quality, optimize performance, and operate the system in production.

---

# Core Rule

> Learn one concept, build one small example, connect it to a real project, test it, and explain it in your own words.

That is the path from AI beginner to AI application developer.
