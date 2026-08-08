# Local-RAG Web Intel
## MCA Project Viva / Examiner Question Bank

**Project type:** Privacy-first AI chatbot using Retrieval-Augmented Generation (RAG)

**Technologies:** Python, Streamlit, LangChain, Ollama, Llama, ChromaDB, FastEmbed, BeautifulSoup4, pypdf, GitHub, Docker, Cloudflare Tunnel, VS Code

---

## Project Introduction

1. What is the title of your project?
2. What problem does your project solve?
3. What is the main objective of the project?
4. What is the novelty of your project?
5. Who are the target users?
6. What are the major modules of the system?
7. What happens when Ollama is not running?
8. Is this a normal chatbot or a RAG chatbot?
9. Why did you select this project?
10. What are the functional requirements?
11. What are the non-functional requirements?
12. What hardware is required to run the system?
13. What software is required?
14. What are the limitations of the current system?
15. What future improvements are possible?

## Recommended Project Explanation

> Local-RAG Web Intel is a privacy-focused chatbot that allows users to add websites and PDF documents and ask questions about their content. The system extracts and cleans the text, divides it into overlapping chunks, converts the chunks into embeddings using FastEmbed, and stores them in ChromaDB. When a user asks a question, the question is embedded and compared with stored vectors. The most relevant chunks are retrieved and sent as context to a local Llama model through Ollama. LangChain manages document processing and model integration, while Streamlit provides the user interface.

---

## System Architecture and Workflow

1. Explain the complete architecture of the project.
2. Explain the flow from document upload to final answer.
3. What are the ingestion, storage, retrieval, generation, and presentation layers?
4. What happens when a website is added?
5. What happens when a PDF is uploaded?
6. What happens when the user asks a question?
7. How does the system decide which chat mode to use?
8. How are sources shown to the user?
9. Why is the chat reset when the knowledge base changes?
10. What is the role of `app.py`?
11. Why are configuration values defined as constants?
12. What are the inputs and outputs of the RAG pipeline?
13. Which parts of the system are local?
14. Which operations may use the internet?
15. What would you change if the system had 1,000 users?

---

## Retrieval-Augmented Generation (RAG)

1. What is RAG?
2. Why is RAG used in this project?
3. What are the main steps in a RAG pipeline?
4. What is the difference between RAG and fine-tuning?
5. Why did you choose RAG instead of fine-tuning?
6. What is retrieval?
7. What is generation?
8. What is semantic search?
9. How is semantic search different from keyword search?
10. What is the RAG context?
11. What is prompt grounding?
12. What is hallucination?
13. How does the project reduce hallucinations?
14. Can RAG completely eliminate hallucinations?
15. What happens when the answer is not in the documents?
16. What is top-k retrieval?
17. Why does the project retrieve three chunks?
18. What happens if top-k is too small?
19. What happens if top-k is too large?
20. What is retrieval precision?
21. What is retrieval recall?
22. How would you evaluate retrieval quality?
23. What is a common weakness of this RAG implementation?
24. What is query expansion?
25. What is reranking?
26. What is hybrid search?
27. How can hybrid search improve this project?
28. How are contradictory documents handled?
29. What happens if the user asks an unrelated question?
30. How can citations be made more accurate?

---

## Text Extraction and Web Scraping

1. What is BeautifulSoup4?
2. Why is BeautifulSoup4 used?
3. What is the purpose of the `requests` library?
4. What is the purpose of the User-Agent header?
5. Why are request timeouts used?
6. Which HTML elements are removed before text extraction?
7. Why are script and style elements removed?
8. Why are headers, footers, and navigation removed?
9. What is web crawling?
10. What type of crawling is implemented?
11. Does the crawler visit external domains?
12. What is the maximum number of crawl pages?
13. Why is crawling limited?
14. How are duplicate URLs avoided?
15. What happens when one page fails during crawling?
16. What happens if a website contains less than 100 characters?
17. What happens with a JavaScript-rendered website?
18. Can the system scrape login-protected content?
19. What are the ethical issues in web scraping?
20. Why should robots.txt and website terms be respected?
21. How can web scraping be improved?
22. Why might Selenium or Playwright be needed?
23. How would you add rate limiting?
24. How would you handle retries?
25. How would you detect duplicate website content?

---

## PDF Processing

1. Which library is used for PDF extraction?
2. How are PDFs processed?
3. Can the system read scanned PDFs?
4. Why do scanned PDFs require OCR?
5. How could Tesseract or OCRmyPDF be integrated?
6. What happens when a PDF has no extractable text?
7. What PDF problems can occur?
8. How are multiple PDF pages combined?
9. How can page numbers be preserved in metadata?
10. How can tables be extracted more accurately?
11. How can encrypted PDFs be handled?
12. What happens if a PDF is corrupted?
13. How would you validate uploaded files?
14. How would you limit PDF size?
15. What improvements would you make to PDF ingestion?

---

## Text Chunking

1. Why are documents divided into chunks?
2. Which text splitter is used?
3. What is the chunk size?
4. What is the chunk overlap?
5. Why is overlap used?
6. What happens when there is no overlap?
7. What happens if overlap is too large?
8. What happens if the chunk size is too large?
9. What happens if the chunk size is too small?
10. Why is the splitter called recursive?
11. Which separators are used?
12. Does the splitter split by characters or tokens?
13. How could chunking be improved?
14. Should different document types use different chunk sizes?
15. What is metadata?
16. What metadata is stored for each chunk?
17. Why is metadata important?
18. How can page numbers and headings be added to metadata?

---

## Embeddings and FastEmbed

1. What is an embedding?
2. Why are embeddings required?
3. Which embedding model is used?
4. Why was `BAAI/bge-small-en-v1.5` selected?
5. Why is FastEmbed used?
6. Does FastEmbed generate answers?
7. What generates the final answer?
8. Are document and query embeddings generated using the same model?
9. What happens if different embedding models are used?
10. What is embedding dimensionality?
11. What is cosine similarity?
12. What is Euclidean distance?
13. Which similarity metric does ChromaDB use?
14. What is the difference between tokens and embeddings?
15. What are the advantages of local embeddings?
16. What are the disadvantages of local embeddings?
17. How can embedding quality be improved?
18. What is a multilingual embedding model?
19. Why might a larger embedding model perform better?
20. When are document embeddings generated?
21. When is the user question embedded?
22. How can embedding generation be cached?
23. What happens if an embedding model cannot be downloaded?
24. Does embedding generation require a GPU?

---

## ChromaDB and Vector Databases

1. What is ChromaDB?
2. Why was ChromaDB selected?
3. What is a vector database?
4. How is a vector database different from a relational database?
5. Where is ChromaDB stored?
6. What is a ChromaDB collection?
7. What is stored in the collection?
8. How are vectors searched?
9. What is persistence?
10. How are duplicate sources handled?
11. How is a source deleted?
12. What happens when the final source is deleted?
13. Why is source metadata used for deletion?
14. How are multiple sources stored together?
15. What is nearest-neighbor search?
16. What is approximate nearest-neighbor search?
17. What is HNSW?
18. What are the limitations of the current ChromaDB design?
19. How would you migrate to a production vector database?
20. How would you back up the vector store?
21. Why should generated ChromaDB files usually be in `.gitignore`?
22. What happens if the ChromaDB directory is deleted?
23. How can collection names be made unique?
24. Why is source replacement important?

---

## LangChain

1. What is LangChain?
2. Why is LangChain used in this project?
3. Which LangChain components are used?
4. What is a LangChain `Document`?
5. What is a retriever?
6. Is the project using a retriever abstraction or direct similarity search?
7. What is a prompt?
8. What is a prompt template?
9. What is a chain?
10. What is `ChatOllama`?
11. What is `HumanMessage`?
12. What is `AIMessage`?
13. What is `SystemMessage`?
14. Why are system messages used?
15. How is chat history sent to the model?
16. Why is only recent chat history included?
17. Why are LangChain versions pinned?
18. What happens if incompatible LangChain versions are installed?
19. Why are `langchain-community` and `langchain-core` installed?
20. How could LangChain’s newer APIs be used in a future version?

---

## Llama and Ollama

1. What is Llama?
2. What is Ollama?
3. Is Ollama an LLM?
4. What is the difference between Llama and Ollama?
5. Which models can the project use?
6. What is the configured default model?
7. How do you download a model?
8. How do you start Ollama?
9. How do you test Ollama?
10. Which endpoint does the application use?
11. How does the application detect Ollama status?
12. What is temperature?
13. What happens at low temperature?
14. What happens at high temperature?
15. What is the default temperature?
16. Why use a local LLM?
17. What are the disadvantages of local LLMs?
18. Does Ollama require internet during every conversation?
19. What data leaves the machine?
20. Can the model access the internet automatically?
21. What is model quantization?
22. Why use a smaller Llama model?
23. What is the context window?
24. What happens if the prompt exceeds the context window?
25. How can LLM response speed be improved?
26. How can the selected model be changed?
27. What happens if no model is installed?
28. Why might a model answer differently each time?
29. What is streaming generation?
30. Why is streaming useful?

### Running Ollama on Windows

Open PowerShell and run:

```powershell
ollama serve
```

Keep that terminal open. In a second PowerShell terminal, download a model:

```powershell
ollama pull llama3.2:3b
```

Test it:

```powershell
ollama run llama3.2:3b
```

Check installed models:

```powershell
ollama list
```

Then run the project:

```powershell
cd "C:\Users\PoojaDevi\Downloads\ChatBotProject-feature-enhanced-chatbot"
streamlit run app.py
```

Open `http://localhost:8501` in the browser. If `ollama serve` reports that the address is already in use, Ollama is already running.

---

## Streamlit User Interface

1. What is Streamlit?
2. Why was Streamlit selected?
3. How does Streamlit execute a Python script?
4. What is `st.session_state`?
5. Why is session state necessary?
6. What values are stored in session state?
7. What is `st.chat_input`?
8. What is `st.chat_message`?
9. How are streamed responses displayed?
10. What controls are available in the sidebar?
11. What is the purpose of the mode badge?
12. What is the purpose of chat export?
13. How is custom CSS added?
14. What is a limitation of Streamlit?
15. How could the application be converted to React?
16. What happens when a Streamlit widget changes?
17. Why must widgets have stable keys?
18. How are buttons used for source management?
19. How are errors displayed to users?
20. How can Streamlit caching improve performance?

---

## Four Chat Modes and Fallbacks

1. What are the four modes in the project?
2. When is AI RAG mode used?
3. When is general AI mode used?
4. When is No-AI search mode used?
5. When is basic rule-based mode used?
6. Why implement fallback modes?
7. What does search mode return?
8. What does basic mode support?
9. What happens if Ollama is unavailable but documents exist?
10. What happens if both Ollama and the knowledge base are unavailable?
11. Can the user manually force AI mode?
12. Why is graceful degradation useful?
13. What are the advantages of a rule-based fallback?
14. What are the limitations of rule-based replies?
15. How could fallback behavior be tested?

---

## Sentiment Analysis

1. What type of sentiment analysis is used?
2. What is a sentiment lexicon?
3. What sentiment categories are supported?
4. Why was a machine-learning sentiment model not used?
5. How does the system avoid substring errors?
6. What is a weakness of keyword sentiment analysis?
7. How would the system classify “This is not good”?
8. Can the system detect sarcasm?
9. Can the system understand negation?
10. How can sentiment analysis be improved?
11. What is the purpose of sentiment analytics?
12. Is sentiment analysis performed locally?
13. Why is whole-word matching important?
14. How are sentiment counts stored?
15. How could multilingual sentiment support be added?

---

## Personalization and Conversation Memory

1. How does the chatbot remember a user’s name?
2. Which patterns are recognized for names?
3. Where is the name stored?
4. Is the name permanently stored?
5. What is session memory?
6. What is long-term memory?
7. How could long-term memory be implemented?
8. How many previous conversation turns are included?
9. Why is only recent history included?
10. What happens when the chat is cleared?
11. How could user preferences be stored securely?
12. Why should users be given memory deletion controls?

---

## Security, Privacy, and Ethics

1. Is the project completely private?
2. Does the project use OpenAI or Gemini APIs?
3. Are API keys required?
4. What security risks exist?
5. What is prompt injection?
6. Can prompt injection be completely prevented?
7. Why is HTML escaping used?
8. Does local processing automatically mean the system is secure?
9. What security improvement should be added first?
10. Is Cloudflare Tunnel safe for sensitive documents?
11. What is the difference between local access and public access?
12. How should uploaded files be validated?
13. How can malicious documents be handled?
14. What is denial of service in this context?
15. Why should file size and crawl limits be enforced?
16. What privacy risks exist when using a public tunnel?
17. How should authentication be added?
18. How should user data be deleted?
19. What ethical concerns exist in website scraping?
20. What information should never be committed to GitHub?

---

## Git and GitHub

1. Why use GitHub?
2. What is Git?
3. What is GitHub?
4. What is a repository?
5. What is a commit?
6. What is a branch?
7. What is a pull request?
8. What is `.gitignore`?
9. Why should `chroma_db` be ignored?
10. What files should never be committed?
11. What is the difference between `git pull` and `git push`?
12. What is a merge conflict?
13. What is the purpose of `requirements.txt`?
14. Why are dependencies pinned?
15. What is version control?
16. How can Git restore an earlier version?
17. What is a remote repository?
18. What is the difference between clone and fork?
19. What is a tag or release?
20. How would you collaborate with another developer?

---

## VS Code and Python Extensions

1. Why was VS Code used?
2. What does the Python extension provide?
3. What is Pylance?
4. What is a Python interpreter?
5. Why must the correct interpreter be selected?
6. What is a virtual environment?
7. Why use a virtual environment?
8. How do you create a virtual environment?
9. How do you activate it in PowerShell?
10. How do you install project requirements?
11. How do you run the Streamlit application?
12. How do you debug the project?
13. What is a breakpoint?
14. What is linting?
15. What is type checking?
16. What is IntelliSense?
17. What is the integrated terminal?
18. How can VS Code Git integration help?
19. What problems occur if the wrong interpreter is selected?
20. Which extensions are useful for this project?

Useful commands:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

---

## Python and Code Concepts

1. Why are type hints used?
2. What is a list?
3. What is a dictionary?
4. What is a tuple?
5. What is a generator?
6. Why are generators used for streaming?
7. What is exception handling?
8. Why are exceptions handled during scraping?
9. What is a regular expression?
10. Where are regular expressions used?
11. What is `hashlib` used for?
12. What is `uuid` used for?
13. What is JSON?
14. Why is JSON used for chat export?
15. What is a function?
16. What is a parameter and return value?
17. What is a Python module?
18. What is an import?
19. What is object-oriented programming?
20. What is the purpose of documentation strings?
21. What is the difference between local and global variables?
22. What is a set and why is it useful for visited URLs?
23. Why is `try/except` important in network applications?
24. What is lazy evaluation?
25. Why is the `yield` keyword useful here?

---

## Docker and Deployment

1. What is Docker?
2. Why use Docker?
3. What does the Dockerfile do?
4. Why is Python 3.11 used?
5. Why is `build-essential` installed?
6. Why does the container use a non-root user?
7. What is `entrypoint.sh`?
8. Why is port 7860 exposed?
9. What is a Docker image?
10. What is a Docker container?
11. What is the difference between an image and a container?
12. What is Cloudflare Tunnel?
13. Is a tunnel the same as hosting?
14. What happens when the local computer shuts down?
15. How can deployment be improved?
16. How can persistent ChromaDB storage be configured?
17. What happens if the model is not included in the Docker image?
18. Why might a Docker image become very large?
19. How could the Docker image be optimized?
20. Why is container health checking important?

---

## Testing and Evaluation

1. What should be tested in this project?
2. What is unit testing?
3. What is integration testing?
4. What is system testing?
5. What is a negative test case?
6. Give a negative test case for PDF upload.
7. How would you test website ingestion?
8. How would you test duplicate sources?
9. How would you test source deletion?
10. How would you test Ollama unavailability?
11. How would you test retrieval quality?
12. How would you measure answer accuracy?
13. What is retrieval precision?
14. What is retrieval recall?
15. How would you test streaming?
16. How would you test chat export?
17. How would you test sentiment classification?
18. What is an expected result?
19. What is a test case?
20. Why should LLM tests not depend only on exact wording?
21. What are performance tests?
22. What are security tests?
23. What is regression testing?
24. What is user acceptance testing?

---

## Performance and Scalability

1. What affects response time?
2. Why is CPU inference slower?
3. How can performance be improved?
4. What can be cached?
5. When are embeddings generated?
6. What is the scalability problem with the current system?
7. How would you support many simultaneous users?
8. How would a GPU improve performance?
9. How does model size affect response time?
10. How does chunk count affect retrieval?
11. How does prompt length affect generation?
12. Why are crawl limits important for performance?
13. Why are summary batches used?
14. What is latency?
15. What is throughput?
16. How can memory usage be reduced?

---

## Limitations and Future Scope

1. What are the main limitations?
2. Why cannot scanned PDFs be processed currently?
3. Why may JavaScript websites fail to scrape?
4. Why is basic sentiment analysis limited?
5. Why is authentication needed?
6. Why is the system dependent on local hardware?
7. What is the risk of prompt injection?
8. What future features can be added?
9. How can OCR be added?
10. How can multilingual support be added?
11. How can voice input and output be added?
12. How can user login be added?
13. How can conversations be persisted?
14. How can hybrid search be added?
15. How can reranking be added?
16. How can source citations be improved?
17. How can multiple users be supported?
18. How can role-based access control be added?
19. How can answer evaluation be automated?
20. How can the system be converted into a production application?

---

## Difficult Examiner Questions with Model Answers

### 1. If the project is local, why does it use internet access?

The application uses the internet only to fetch websites explicitly provided by the user. Embedding generation, vector search, document processing, and LLM inference are performed locally. If the public Cloudflare tunnel is enabled, requests can also reach the local application through that tunnel.

### 2. Can you claim that the project is 100% private when using Cloudflare Tunnel?

The local-only privacy claim applies when the application is used locally without a public tunnel. Cloudflare Tunnel exposes the application publicly, so sensitive documents should not be used without authentication and access controls.

### 3. Why not use OpenAI embeddings?

OpenAI embeddings require an external API, an API key, and sending document data outside the machine. FastEmbed provides local CPU-based embeddings and supports the project’s privacy objective.

### 4. Why not send the complete document to Llama?

A complete document may exceed the model context window, increase latency, and contain irrelevant information. Retrieving only relevant chunks is more efficient and improves focus.

### 5. Why can the model still give a wrong answer with RAG?

The retrieval stage may return incomplete or irrelevant content, the source may contain conflicting information, or the language model may still generate unsupported text. RAG reduces hallucinations but cannot guarantee perfect answers.

### 6. What if two documents contain contradictory information?

The system provides the retrieved source snippets to the model and instructs it to compare differences. A future version should include source authority, publication dates, contradiction detection, and clearer citations.

### 7. What if a website changes after ingestion?

The website must be added again. The application removes the old chunks for the same source and adds the updated chunks, preventing duplication.

### 8. What if two PDFs have the same filename?

The current source-name approach may treat them as the same source. A stronger implementation would use a file hash or unique source identifier along with the filename.

### 9. Why does the system reset chat when the knowledge base changes?

Previous answers may have been based on documents that were deleted or updated. Resetting prevents outdated context from being mixed with the new knowledge base.

### 10. What is the strongest technical contribution of the project?

The project combines local LLM inference, semantic retrieval, multi-source ingestion, persistent vector storage, source-aware answers, graceful fallback modes, streaming, sentiment analysis, and personalization in one application.

---

## Top 20 Questions to Memorize

1. What is RAG?
2. Explain the complete project pipeline.
3. Why are embeddings used?
4. Why is ChromaDB used?
5. Why is LangChain used?
6. What is Ollama?
7. What is the difference between Llama and Ollama?
8. Why is FastEmbed used?
9. Explain chunk size and overlap.
10. How does semantic search work?
11. How are duplicate documents handled?
12. What happens when Ollama is unavailable?
13. What is Streamlit session state?
14. What are the project limitations?
15. How is privacy maintained?
16. How does BeautifulSoup extract website text?
17. How are PDFs processed?
18. What is temperature?
19. How would you improve the project?
20. Explain the architecture from user question to final answer.

## Final One-Minute Answer

> The system is a local RAG-based chatbot. It accepts websites and PDFs, extracts their text, cleans the content, and splits it into overlapping chunks. FastEmbed converts the chunks into vectors, and ChromaDB stores the vectors with source metadata. When the user asks a question, the query is converted into a vector and the most relevant chunks are retrieved using semantic similarity. These chunks are added to a grounded prompt and sent to a local Llama model through Ollama. LangChain connects the document, vector, and model components, while Streamlit provides the interface. The application also supports streaming, source tracking, sentiment analysis, personalization, chat export, and fallback modes when AI or documents are unavailable.
