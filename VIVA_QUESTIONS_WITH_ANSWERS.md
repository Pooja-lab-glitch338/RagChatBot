# Local-RAG Web Intel
## Viva Questions with Answers

**Project:** Privacy-first AI chatbot using Retrieval-Augmented Generation

**Technology stack:** Python, Streamlit, LangChain, Ollama, Llama, ChromaDB, FastEmbed, BeautifulSoup4, pypdf, GitHub, Docker, and Cloudflare Tunnel.

---

## 1. Project Basics

### Q1. What is the title of your project?
**Answer:** The title of my project is **Local-RAG Web Intel**, an AI-powered chatbot that answers questions from websites and PDF documents using local artificial intelligence.

### Q2. What is the main objective of the project?
**Answer:** The main objective is to create a privacy-focused chatbot that can understand user-provided websites and PDFs, retrieve relevant information, and generate useful answers without sending data to cloud AI services.

### Q3. What problem does the project solve?
**Answer:** Traditional chatbots cannot answer questions about private or newly added documents. Cloud AI services may also create privacy and cost concerns. This project solves both problems by using local document retrieval and local LLM inference.

### Q4. Who can use this system?
**Answer:** Students, researchers, organizations, legal teams, healthcare users, and anyone who needs to question private documents or websites can use it.

### Q5. What are the main modules?
**Answer:** The main modules are website scraping, PDF extraction, text cleaning, text chunking, embedding generation, ChromaDB storage, semantic retrieval, Ollama-based answer generation, Streamlit UI, sentiment analysis, personalization, analytics, and chat export.

### Q6. What is the main contribution of the project?
**Answer:** The main contribution is integrating local LLM inference, RAG, multi-source ingestion, persistent vector storage, source tracking, streaming responses, fallback modes, sentiment analysis, and personalization into one application.

### Q7. What is the complete project workflow?
**Answer:** The user adds a website or PDF. The system extracts and cleans its text, divides it into overlapping chunks, generates embeddings, and stores them in ChromaDB. When the user asks a question, the question is embedded, similar chunks are retrieved, and those chunks are sent to a local Llama model through Ollama to generate a grounded answer.

### Q8. Why did you choose this project?
**Answer:** I chose this project because it combines artificial intelligence, natural language processing, information retrieval, privacy, and practical document-question-answering in one useful application.

### Q9. What are the functional requirements?
**Answer:** The system should accept websites and PDFs, create a knowledge base, answer questions, show sources, support model selection, stream answers, provide fallback modes, analyze sentiment, personalize responses, and export chats.

### Q10. What are the non-functional requirements?
**Answer:** The system should be private, usable, reliable, reasonably fast, maintainable, portable, and able to handle errors gracefully.

---

## 2. RAG

### Q11. What is RAG?
**Answer:** RAG means Retrieval-Augmented Generation. It retrieves relevant information from a knowledge base and supplies that information to a language model before the model generates an answer.

### Q12. Why is RAG used?
**Answer:** RAG allows the chatbot to answer questions about current, private, or user-provided information without retraining the language model.

### Q13. What are the steps of RAG?
**Answer:** The steps are document loading, text extraction, cleaning, chunking, embedding generation, vector storage, query embedding, similarity search, context construction, and answer generation.

### Q14. What is the difference between RAG and fine-tuning?
**Answer:** RAG adds information at query time through retrieval. Fine-tuning changes the model’s learned parameters using training data. RAG is easier to update and does not require model training.

### Q15. Why did you choose RAG instead of fine-tuning?
**Answer:** RAG is cheaper, easier to update, suitable for changing documents, and does not require a large training dataset or expensive hardware.

### Q16. What is semantic search?
**Answer:** Semantic search finds content based on meaning rather than only matching exact keywords. A question using different words can still match a relevant document chunk.

### Q17. What is top-k retrieval?
**Answer:** Top-k retrieval means selecting the k most relevant document chunks for a query. This project normally retrieves three chunks.

### Q18. Why are three chunks retrieved?
**Answer:** Three chunks provide useful context while keeping the prompt small enough for faster processing and lower memory usage.

### Q19. What happens if top-k is too small?
**Answer:** The system may miss important information needed to answer the question.

### Q20. What happens if top-k is too large?
**Answer:** The prompt may contain irrelevant information, increase processing time, and exceed the model context window.

### Q21. What is hallucination?
**Answer:** Hallucination occurs when a language model generates information that is incorrect or unsupported by the available evidence.

### Q22. How does your project reduce hallucination?
**Answer:** The retrieved context is included in a system prompt that instructs the model to use only that context and say that it does not know when the answer is unavailable.

### Q23. Can RAG completely eliminate hallucinations?
**Answer:** No. RAG reduces hallucinations, but incorrect retrieval, incomplete context, conflicting sources, or model behavior can still produce an incorrect answer.

### Q24. What happens if the answer is not in the documents?
**Answer:** The model is instructed to say that it does not know instead of inventing an answer.

### Q25. How can RAG accuracy be improved?
**Answer:** Accuracy can be improved using better chunking, stronger embeddings, hybrid keyword and vector search, reranking, improved metadata, better prompts, and evaluation using known questions and answers.

---

## 3. Embeddings and FastEmbed

### Q26. What is an embedding?
**Answer:** An embedding is a numerical vector representing the meaning of text. Similar meanings are represented by vectors that are close together in vector space.

### Q27. Why are embeddings needed?
**Answer:** Embeddings allow the system to compare a user’s question with document chunks mathematically and retrieve semantically related content.

### Q28. Which embedding model is used?
**Answer:** The project uses `BAAI/bge-small-en-v1.5` through FastEmbed.

### Q29. What is FastEmbed?
**Answer:** FastEmbed is a lightweight embedding library designed for efficient local inference, especially on CPU.

### Q30. Does FastEmbed generate the final answer?
**Answer:** No. FastEmbed only converts text into vectors. Ollama runs the language model that generates the final answer.

### Q31. Are document and query embeddings generated using the same model?
**Answer:** Yes. They must use the same embedding model and vector space for correct similarity comparison.

### Q32. What happens if different embedding models are used?
**Answer:** The vectors may not be comparable, causing inaccurate retrieval.

### Q33. What is cosine similarity?
**Answer:** Cosine similarity measures the angle between two vectors. Vectors pointing in similar directions represent semantically similar text.

### Q34. What are the benefits of local embeddings?
**Answer:** They provide privacy, no API cost, no API key requirement, offline processing, and predictable local behavior.

### Q35. What are their disadvantages?
**Answer:** They require local CPU, memory, and storage. A small local model may also be less accurate than a larger cloud model.

### Q36. When are document embeddings generated?
**Answer:** They are generated when a website or PDF is added to the knowledge base.

### Q37. When is the user query embedded?
**Answer:** It is embedded when the user submits a question for similarity search.

---

## 4. Chunking

### Q38. Why are documents split into chunks?
**Answer:** Large documents may exceed the model context window. Smaller chunks improve retrieval precision and reduce prompt size.

### Q39. Which splitter is used?
**Answer:** The project uses LangChain’s `RecursiveCharacterTextSplitter`.

### Q40. What is the chunk size?
**Answer:** The chunk size is 1000 characters.

### Q41. What is the chunk overlap?
**Answer:** The overlap is 100 characters.

### Q42. Why is overlap used?
**Answer:** Overlap preserves context at chunk boundaries so that a sentence or idea is not completely divided between two chunks.

### Q43. What happens if the chunk size is too large?
**Answer:** Retrieval becomes less precise and the prompt becomes larger.

### Q44. What happens if the chunk size is too small?
**Answer:** Each chunk may lack enough context to represent a complete idea.

### Q45. What is metadata?
**Answer:** Metadata is additional information stored with a chunk, such as the source name and chunk ID.

### Q46. Why is metadata important?
**Answer:** Metadata supports citations, source deletion, source replacement, sorting, and source-specific summaries.

---

## 5. ChromaDB

### Q47. What is ChromaDB?
**Answer:** ChromaDB is a vector database used to store embeddings, document text, and metadata and perform similarity searches.

### Q48. Why did you choose ChromaDB?
**Answer:** ChromaDB is open source, easy to run locally, integrates with LangChain, supports persistence, and is suitable for an academic RAG application.

### Q49. Where is ChromaDB stored?
**Answer:** It is stored in the local `./chroma_db` directory.

### Q50. What is a collection?
**Answer:** A collection is a logical group of documents, embeddings, and metadata in ChromaDB.

### Q51. What is stored in the collection?
**Answer:** The collection stores chunk text, embedding vectors, source metadata, and chunk IDs.

### Q52. How are duplicate sources handled?
**Answer:** Before re-adding a source, the system deletes existing chunks with the same source name and adds the updated chunks.

### Q53. Why is source replacement important?
**Answer:** It prevents duplicate chunks and ensures that updated website or PDF content replaces old content.

### Q54. How is a source deleted?
**Answer:** Chunks are deleted from the ChromaDB collection using the source metadata.

### Q55. What happens when the last source is removed?
**Answer:** The collection is deleted, the vector store is cleared, and the source list becomes empty.

### Q56. How is a vector database different from a relational database?
**Answer:** A relational database searches structured values using queries and indexes. A vector database searches numerical vectors based on similarity.

### Q57. What is persistence?
**Answer:** Persistence means saving vector data to disk so it can remain available instead of disappearing when the program stops.

### Q58. What is a limitation of the current ChromaDB design?
**Answer:** It is suitable for local and small-scale use but requires additional architecture for secure, high-volume, multi-user production deployment.

---

## 6. LangChain

### Q59. What is LangChain?
**Answer:** LangChain is a framework for building applications with language models, documents, prompts, vector stores, retrievers, and message histories.

### Q60. How is LangChain used in this project?
**Answer:** It is used for text splitting, document objects, ChromaDB integration, Ollama integration, chat messages, and streaming model responses.

### Q61. What is a LangChain Document?
**Answer:** A Document contains page content and metadata.

### Q62. What is ChatOllama?
**Answer:** `ChatOllama` is a LangChain integration that sends messages to a language model running on the local Ollama server.

### Q63. What is a SystemMessage?
**Answer:** A SystemMessage contains instructions that define how the language model should behave.

### Q64. What is a HumanMessage?
**Answer:** A HumanMessage represents the user’s question or instruction.

### Q65. What is an AIMessage?
**Answer:** An AIMessage represents a previous response generated by the assistant.

### Q66. Why are LangChain versions pinned?
**Answer:** LangChain has had breaking API changes. Pinning versions ensures that the project uses compatible packages and APIs.

---

## 7. Llama and Ollama

### Q67. What is Llama?
**Answer:** Llama is a family of large language models developed by Meta.

### Q68. What is Ollama?
**Answer:** Ollama is a local runtime and server used to download, manage, and run language models on a computer.

### Q69. Is Ollama an LLM?
**Answer:** No. Ollama is the model-serving platform. Llama is one model family that Ollama can run.

### Q70. What is the difference between Llama and Ollama?
**Answer:** Llama is the artificial intelligence model, while Ollama is the software that runs the model locally.

### Q71. Which model can the project use?
**Answer:** The project can use any model installed in Ollama, such as Llama or Gemma. The default configuration uses `llama3`.

### Q72. What is temperature?
**Answer:** Temperature controls the randomness of model output. Lower values produce more focused answers, while higher values produce more varied answers.

### Q73. What is the default temperature?
**Answer:** The default temperature is 0.7 and it can be changed using the Streamlit slider.

### Q74. What are the benefits of local LLM inference?
**Answer:** It provides privacy, no cloud API cost, no API key, offline operation after model download, and control over the selected model.

### Q75. What are the disadvantages?
**Answer:** Local inference can be slower, requires RAM and storage, depends on local hardware, and may provide lower quality than larger cloud models.

### Q76. Does Ollama require internet for every question?
**Answer:** No. After the model is downloaded, questions can be answered locally. Internet is only needed for downloading models or fetching user-provided websites.

### Q77. What is model quantization?
**Answer:** Quantization reduces the numerical precision of model parameters, making the model smaller and faster while usually accepting a small quality trade-off.

### Q78. How do you check whether Ollama is running?
**Answer:** The application sends a request to Ollama’s local `/api/tags` endpoint. It also displays the connection status in the sidebar.

### Q79. How do you download an Ollama model?
**Answer:** I use `ollama pull llama3.2:3b` in PowerShell.

### Q80. How do you run Ollama?
**Answer:** I start the server with `ollama serve`. In another terminal, I can test a model with `ollama run llama3.2:3b`.

### Q81. How do you check installed models?
**Answer:** I use the command `ollama list`.

---

## 8. Website Scraping and PDFs

### Q82. What is BeautifulSoup4?
**Answer:** BeautifulSoup4 is a Python library used to parse HTML and extract readable text from web pages.

### Q83. Why are script, style, header, footer, and navigation tags removed?
**Answer:** These elements usually contain layout, code, menus, or repeated content rather than the main information needed for question answering.

### Q84. Why are timeouts used in web requests?
**Answer:** Timeouts prevent the application from waiting forever if a website is slow or unavailable.

### Q85. What is web crawling?
**Answer:** Web crawling means automatically visiting linked pages. This project follows same-domain links and has a maximum crawl limit.

### Q86. Why is crawling limited?
**Answer:** To reduce processing time, prevent uncontrolled requests, protect system resources, and avoid excessive load on websites.

### Q87. Can the scraper handle JavaScript websites?
**Answer:** Basic requests and BeautifulSoup may not see content generated only by JavaScript. Selenium or Playwright would be needed for those sites.

### Q88. Which library extracts PDF text?
**Answer:** The project uses `pypdf`.

### Q89. Can scanned PDFs be read?
**Answer:** Usually not, because scanned PDFs contain images rather than a text layer. OCR must be added for scanned documents.

### Q90. How can OCR be added?
**Answer:** OCR can be added using tools such as Tesseract or OCRmyPDF before sending the extracted text to the chunking stage.

### Q91. What happens when a PDF contains insufficient text?
**Answer:** The application shows an error indicating that the PDF may be scanned, image-based, empty, or invalid.

---

## 9. Streamlit

### Q92. What is Streamlit?
**Answer:** Streamlit is a Python framework for quickly creating interactive web applications and data or AI interfaces.

### Q93. Why was Streamlit selected?
**Answer:** It allows rapid development using Python and provides built-in widgets, chat components, file upload, download, sidebar, and streaming support.

### Q94. What is Streamlit session state?
**Answer:** Session state stores values between Streamlit script reruns, such as messages, sources, vector stores, settings, and user information.

### Q95. Why is session state necessary?
**Answer:** Streamlit reruns the script after widget interactions. Session state prevents chat history and application data from disappearing during those reruns.

### Q96. What is `st.chat_input`?
**Answer:** It is a Streamlit widget that accepts a user’s chat message.

### Q97. What is `st.chat_message`?
**Answer:** It displays a message as either a user message or an assistant message in the chat interface.

### Q98. How is streaming implemented?
**Answer:** `ChatOllama.stream()` yields response chunks, and Streamlit displays them incrementally using `st.write_stream`.

### Q99. Why is streaming useful?
**Answer:** It improves user experience because the user sees the answer immediately instead of waiting for the complete response.

### Q100. What controls are available in the sidebar?
**Answer:** The sidebar contains Ollama status, chat mode, model selection, temperature, website input, PDF upload, knowledge-base source controls, summaries, and analytics.

### Q101. What is a limitation of Streamlit?
**Answer:** Streamlit is excellent for prototypes and small applications, but complex production applications may need a separate frontend such as React and a backend API.

---

## 10. Fallback Modes

### Q102. What are the four chat modes?
**Answer:** The four modes are AI with RAG, general AI chat, No-AI semantic search, and basic rule-based chat.

### Q103. When is AI with RAG used?
**Answer:** It is used when Ollama is available and the knowledge base contains sources.

### Q104. When is general AI mode used?
**Answer:** It is used when Ollama is available but no website or PDF has been added.

### Q105. When is No-AI search mode used?
**Answer:** It is used when documents exist but Ollama is unavailable. The system returns relevant passages instead of generating an AI answer.

### Q106. When is basic mode used?
**Answer:** It is used when neither Ollama nor a knowledge base is available. It provides simple greetings, thanks, sentiment responses, and personalization.

### Q107. Why are fallback modes important?
**Answer:** They prevent the application from becoming unusable when Ollama is stopped, no model is installed, or the user has not added documents.

---

## 11. Sentiment and Personalization

### Q108. What type of sentiment analysis is used?
**Answer:** The project uses a local lexicon-based method that counts positive and negative words.

### Q109. What are the sentiment categories?
**Answer:** The categories are positive, negative, and neutral.

### Q110. Why was a keyword method selected?
**Answer:** It is fast, simple, local, explainable, and does not require an additional machine-learning dependency.

### Q111. What is a weakness of keyword sentiment analysis?
**Answer:** It may not understand sarcasm, negation, context, mixed emotions, or languages not included in the word lists.

### Q112. How does the project avoid matching part of a word?
**Answer:** It uses regular expressions and whole-word matching, so a word such as “fun” is not incorrectly matched inside “function”.

### Q113. How does the chatbot remember a name?
**Answer:** It detects phrases such as “my name is Alex” using regular expressions and stores the name in Streamlit session state.

### Q114. Is the user’s name stored permanently?
**Answer:** No. It is stored only for the current session unless a future persistent user-memory feature is added.

---

## 12. Security and Privacy

### Q115. Does the project use OpenAI or Gemini APIs?
**Answer:** No. The application uses local FastEmbed embeddings and a local Ollama model.

### Q116. What data can leave the computer?
**Answer:** Website requests go to the URLs entered by the user. If Cloudflare Tunnel is enabled, traffic can also pass through the public tunnel. Local document processing and AI inference do not use cloud AI APIs.

### Q117. Is the project completely private when using Cloudflare Tunnel?
**Answer:** No. The local-only privacy claim applies when the application is not publicly exposed. A public tunnel requires authentication and careful handling of sensitive data.

### Q118. What is prompt injection?
**Answer:** Prompt injection is malicious or misleading text in a document that tries to make the language model ignore its intended instructions.

### Q119. Can prompt injection be completely prevented?
**Answer:** No. Risk can be reduced with strong prompts, content filtering, source validation, access controls, and output verification.

### Q120. Why is HTML escaping used?
**Answer:** HTML escaping prevents user-provided source names and filenames from being interpreted as executable or unsafe HTML.

### Q121. What security improvements are needed?
**Answer:** Authentication, authorization, upload size limits, file validation, rate limiting, prompt-injection defenses, secure tunnel access, logging, and data deletion controls should be added.

---

## 13. GitHub and VS Code

### Q122. Why is GitHub used?
**Answer:** GitHub provides version control, backup, collaboration, issue tracking, and a history of project changes.

### Q123. What is Git?
**Answer:** Git is a distributed version-control system used to track changes in source code.

### Q124. What is a commit?
**Answer:** A commit is a saved snapshot of changes in a Git repository.

### Q125. What is `.gitignore`?
**Answer:** `.gitignore` specifies files and folders that Git should not track, such as virtual environments, secrets, cache files, and generated vector databases.

### Q126. Why should secrets not be committed?
**Answer:** Anyone with repository access may misuse API keys, passwords, connection strings, or private data.

### Q127. Why are dependency versions pinned?
**Answer:** Pinned versions make installation reproducible and prevent unexpected breaking changes.

### Q128. Why use VS Code?
**Answer:** VS Code provides code editing, IntelliSense, debugging, integrated terminals, Git support, extensions, and project navigation.

### Q129. What is Pylance?
**Answer:** Pylance is a Python language server that provides IntelliSense, type checking, code navigation, and diagnostics.

### Q130. What is a virtual environment?
**Answer:** A virtual environment is an isolated Python installation for a project’s dependencies.

### Q131. How do you create and activate a virtual environment?
**Answer:** Use:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Q132. How do you install dependencies?
**Answer:** Use:

```powershell
pip install -r requirements.txt
```

### Q133. How do you run the application?
**Answer:** Use:

```powershell
streamlit run app.py
```

---

## 14. Docker and Deployment

### Q134. What is Docker?
**Answer:** Docker packages an application and its dependencies into a container that can run consistently in different environments.

### Q135. Why use Docker?
**Answer:** Docker provides dependency isolation, reproducible deployment, portability, and easier environment setup.

### Q136. What does the Dockerfile do?
**Answer:** It starts from Python 3.11, installs system dependencies and Ollama, installs Python packages, copies the project, downloads a model, and exposes the application port.

### Q137. Why use a non-root user in Docker?
**Answer:** Running as a non-root user reduces the impact of security vulnerabilities inside the container.

### Q138. What is `entrypoint.sh`?
**Answer:** It is the container startup script that starts the Ollama server and Streamlit application.

### Q139. What is Cloudflare Tunnel?
**Answer:** Cloudflare Tunnel creates a public URL that forwards requests to the locally running Streamlit application.

### Q140. Is Cloudflare Tunnel the same as hosting?
**Answer:** No. The application continues to run on the local computer. The tunnel only provides temporary public access.

### Q141. What happens when the local computer is turned off?
**Answer:** The Streamlit application and public tunnel become unavailable.

---

## 15. Testing and Future Scope

### Q142. What should be tested?
**Answer:** Website ingestion, PDF ingestion, invalid URLs, scanned PDFs, duplicate sources, source deletion, retrieval, Ollama failure, empty knowledge bases, streaming, sentiment analysis, and chat export should be tested.

### Q143. What is unit testing?
**Answer:** Unit testing tests individual functions independently.

### Q144. What is integration testing?
**Answer:** Integration testing checks whether multiple components work correctly together, such as ChromaDB, embeddings, LangChain, and Ollama.

### Q145. What is system testing?
**Answer:** System testing checks the complete application from the user’s point of view.

### Q146. How would you test retrieval quality?
**Answer:** I would add documents containing known facts, ask questions using different wording, verify that the correct chunks are retrieved, and check source attribution.

### Q147. What are the main limitations?
**Answer:** The project currently has limited OCR, limited multilingual support, basic sentiment analysis, no built-in authentication, local hardware dependency, possible prompt injection, and incomplete support for JavaScript websites.

### Q148. What future features can be added?
**Answer:** OCR, multilingual models, voice input and output, user authentication, persistent conversation history, hybrid search, reranking, improved citations, multiple-user support, role-based access, and automated evaluation can be added.

### Q149. How can multiple users be supported?
**Answer:** The system would need authentication, user IDs, separate collections or namespaces, server-side sessions, access controls, and a shared production database.

### Q150. How can the project be improved for production?
**Answer:** I would separate the frontend and backend, add authentication, use a production vector database, add monitoring and tests, enforce file and request limits, use secure persistent storage, and deploy on suitable hardware.

---

## One-Minute Final Answer

> My project is Local-RAG Web Intel, a privacy-focused chatbot that answers questions about websites and PDF documents. The system extracts and cleans source text, splits it into overlapping chunks, and converts each chunk into an embedding using FastEmbed. ChromaDB stores the embeddings with source metadata. When the user asks a question, the query is embedded and compared with stored vectors. The most relevant chunks are retrieved and placed into a grounded prompt. A local Llama model running through Ollama generates the response, while LangChain manages documents, messages, embeddings, vector-store integration, and streaming. Streamlit provides the user interface and session state. The system also includes source tracking, chat export, sentiment analysis, personalization, summaries, and fallback modes when Ollama or documents are unavailable.

---

## Commands to Demonstrate the Project

```powershell
# Start Ollama
ollama serve

# Download a local model
ollama pull llama3.2:3b

# Test the model
ollama run llama3.2:3b

# Check installed models
ollama list

# Open the project folder
cd "C:\Users\PoojaDevi\Downloads\ChatBotProject-feature-enhanced-chatbot"

# Install Python dependencies
pip install -r requirements.txt

# Start Streamlit
streamlit run app.py
```

Open the application at `http://localhost:8501`.
