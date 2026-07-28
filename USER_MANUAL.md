# USER MANUAL

---

# **LOCAL-RAG WEB INTEL**
## **User Manual & Installation Guide**

**Version:** 1.0.0  
**Date:** May 16, 2026  
**Author:** [Your Name]

---

## **TABLE OF CONTENTS**

1. [Introduction](#1-introduction)
2. [System Requirements](#2-system-requirements)
3. [Installation Guide](#3-installation-guide)
4. [Getting Started](#4-getting-started)
5. [Using the Chatbot](#5-using-the-chatbot)
6. [Advanced Features](#6-advanced-features)
7. [Troubleshooting](#7-troubleshooting)
8. [FAQs](#8-faqs)
9. [Glossary](#9-glossary)

---

## **1. INTRODUCTION**

### **1.1 What is Local-RAG Web Intel?**

Local-RAG Web Intel is an AI-powered chatbot system that runs entirely on your computer, ensuring complete privacy and no recurring costs. It combines three powerful modes:

- **📝 Rule-Based Mode:** Traditional chatbot for quick interactions
- **🧠 AI Mode:** Intelligent conversations using local AI models
- **🌐 RAG Mode:** Chat with any website's content

### **1.2 Key Benefits**

✅ **100% Private:** All processing happens locally  
✅ **Free Forever:** No subscription fees  
✅ **Offline-Ready:** Works without internet (except web scraping)  
✅ **Smart:** Uses advanced AI models (LLaMA3, Gemma)  
✅ **Flexible:** Switch between models and modes  

### **1.3 Who Is This For?**

- Students researching topics
- Developers needing code help
- Researchers analyzing documents
- Anyone wanting a private AI assistant

---

## **2. SYSTEM REQUIREMENTS**

### **2.1 Minimum Requirements**

| Component | Requirement |
|-----------|-------------|
| **Operating System** | Windows 10/11, macOS 11+, Ubuntu 20.04+ |
| **Processor** | Intel Core i5 or equivalent |
| **RAM** | 8 GB |
| **Storage** | 10 GB free space |
| **Internet** | Required for initial setup only |
| **Browser** | Chrome 90+, Firefox 85+, Edge 90+ |

### **2.2 Recommended Requirements**

| Component | Recommendation |
|-----------|----------------|
| **Operating System** | Windows 11 |
| **Processor** | Intel Core i7 or equivalent |
| **RAM** | 16 GB |
| **Storage** | 20 GB SSD |
| **Internet** | 50 Mbps for faster downloads |

### **2.3 Software Prerequisites**

```
✅ Python 3.10 or higher
✅ Git (for cloning repository)
✅ Modern web browser
✅ Administrator rights (for installation)
```

---

## **3. INSTALLATION GUIDE**

### **Step-by-Step Installation**

---

### **STEP 1: Install Python** ⏱️ 5 minutes

**Windows:**
```powershell
# Download from: https://www.python.org/downloads/
# During installation:
☑ Check "Add Python to PATH"
☑ Check "Install pip"

# Verify installation:
python --version
# Should show: Python 3.13.7 or higher
```

**macOS:**
```bash
# Using Homebrew:
brew install python@3.13

# Verify:
python3 --version
```

**Linux:**
```bash
sudo apt update
sudo apt install python3.13 python3-pip

# Verify:
python3 --version
```

---

### **STEP 2: Clone Repository** ⏱️ 2 minutes

```bash
# Open Terminal/PowerShell
# Navigate to desired location:
cd C:\Users\YourName\Downloads  # Windows
# or
cd ~/Downloads  # macOS/Linux

# Clone the repository:
git clone https://github.com/Pooja-lab-glitch/ChatBotProject.git

# Navigate into project:
cd ChatBotProject
```

**Alternative (if Git not installed):**
1. Go to: https://github.com/Pooja-lab-glitch/ChatBotProject
2. Click "Code" → "Download ZIP"
3. Extract to desired location

---

### **STEP 3: Create Virtual Environment** ⏱️ 2 minutes

```bash
# Create virtual environment:
python -m venv .venv

# Activate it:
# Windows PowerShell:
.venv\Scripts\Activate.ps1

# Windows Command Prompt:
.venv\Scripts\activate.bat

# macOS/Linux:
source .venv/bin/activate

# You should see (.venv) in your terminal prompt
```

---

### **STEP 4: Install Dependencies** ⏱️ 10 minutes

```bash
# Upgrade pip first:
python -m pip install --upgrade pip

# Install all requirements:
pip install -r requirements.txt

# This will install:
# ✅ Streamlit (Web UI)
# ✅ LangChain (AI Framework)
# ✅ ChromaDB (Vector Database)
# ✅ FastEmbed (Embeddings)
# ✅ Ollama (Client)
# ✅ BeautifulSoup (Web Scraping)
# ... and more
```

**Expected Output:**
```
Successfully installed streamlit-1.57.0 langchain-1.3.1 ...
```

---

### **STEP 5: Install Ollama** ⏱️ 5 minutes

**Windows:**
```powershell
# Download installer:
# Visit: https://ollama.ai/download/windows

# Run OllamaSetup.exe
# Follow installation wizard
```

**macOS:**
```bash
# Using Homebrew:
brew install ollama

# Or download from:
# https://ollama.ai/download/mac
```

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Verify Installation:**
```bash
# Refresh PATH (Windows):
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")

# Check version:
ollama --version
# Should show: ollama version 0.24.0 or higher
```

---

### **STEP 6: Download AI Models** ⏱️ 15-30 minutes

```bash
# Pull Gemma 2B (Fast model - 1.7 GB):
ollama pull gemma:2b
# Download time: ~5-10 minutes (depends on internet speed)

# Pull LLaMA3 (High-quality model - 4.7 GB):
ollama pull llama3
# Download time: ~15-20 minutes

# Verify models:
ollama list
# Should show:
# NAME             ID              SIZE      MODIFIED
# gemma:2b         ...             1.7 GB    X minutes ago
# llama3:latest    ...             4.7 GB    X minutes ago
```

---

### **STEP 7: Start Ollama Server** ⏱️ 1 minute

**Open a NEW terminal/PowerShell window:**

```bash
# Start Ollama server (keep this running):
ollama serve

# Expected output:
# Ollama server started on http://localhost:11434
```

**Important:** Keep this terminal window open while using the chatbot.

---

### **STEP 8: Launch Chatbot** ⏱️ 1 minute

**In ANOTHER terminal (with virtual environment activated):**

```bash
# Navigate to project directory:
cd C:\Users\YourName\Downloads\ChatBotProject

# Activate virtual environment (if not already):
.venv\Scripts\Activate.ps1  # Windows
source .venv/bin/activate    # macOS/Linux

# Run the chatbot:
streamlit run simple_chatbot.py
```

**Expected Output:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

---

### **STEP 9: Open in Browser** ⏱️ 1 minute

1. **Automatic:** Browser should open automatically
2. **Manual:** Go to http://localhost:8501

**You should see:**
- Welcome message from chatbot
- Sidebar with settings
- Chat input box

🎉 **Installation Complete!**

---

## **4. GETTING STARTED**

### **4.1 First Launch Checklist**

When you first open the chatbot:

```
✅ Check sidebar shows "ChatBot Settings"
✅ Verify "⚠️ Ollama Not Running" changes to "✅ Ollama Connected"
   (If not, restart Ollama server)
✅ Chat interface is visible
✅ Welcome message displayed
```

### **4.2 Quick Start Guide**

**Try these first interactions:**

```
1. Type: "Hello"
   Expected: Greeting response

2. Type: "My name is [Your Name]"
   Expected: "Nice to meet you, [Name]!"

3. Type: "Tell me a joke"
   Expected: Programming joke

4. Check sidebar analytics
   Expected: Message count increases
```

---

## **5. USING THE CHATBOT**

### **5.1 Mode 1: Rule-Based Chat** (Default)

**When to Use:**
- Quick greetings
- Simple questions
- Testing the interface

**How to Use:**
1. Leave "Enable AI Mode" **UNCHECKED**
2. Type your message
3. Press Enter or click Send

**Examples:**
```
✅ "Hello"
✅ "How are you?"
✅ "Tell me a joke"
✅ "What time is it?"
✅ "My name is Alex"
```

**Features:**
- **Instant responses** (no delay)
- **Sentiment detection**
- **Name remembering**
- **Pre-programmed answers**

---

### **5.2 Mode 2: AI-Powered Chat**

**When to Use:**
- Complex questions
- Creative writing
- Explanations
- General knowledge

**How to Enable:**

1. **Check Ollama Status:**
   - Look at sidebar
   - Should show "✅ Ollama Connected" (green)
   - If shows "⚠️ Ollama Not Running" → Restart Ollama

2. **Enable AI Mode:**
   - Check ☑ "Enable AI Mode" checkbox
   - Status changes to "🧠 AI Ready: gemma:2b"

3. **Select Model (Optional):**
   - Click dropdown under "AI Model"
   - Choose:
     - **gemma:2b** → Fast (5-10 seconds)
     - **llama3** → High quality (15-30 seconds)

4. **Adjust Creativity (Optional):**
   - Use "Creativity" slider
   - **0.0-0.3** → Focused, factual
   - **0.4-0.7** → Balanced
   - **0.8-1.0** → Creative, varied

**Example Conversations:**

**Simple Question:**
```
You: What is Python?

AI: Python is a high-level, interpreted programming language 
known for its clear syntax and readability. It's widely used 
in web development, data science, artificial intelligence, 
and automation. Created by Guido van Rossum in 1991...
```

**Creative Request:**
```
You: Write a haiku about programming

AI: Code flows like water,
    Bugs lurk in silent shadows,
    Coffee fuels the fix.
```

**Explanation:**
```
You: Explain machine learning in simple terms

AI: Machine learning is like teaching a computer to recognize 
patterns by showing it examples. Instead of programming explicit 
rules, you feed it data and it learns to make predictions or 
decisions on its own...
```

---

### **5.3 Mode 3: RAG Mode (Chat with Websites)**

**When to Use:**
- Research from specific websites
- Fact-checking
- Learning from articles
- Comparing sources

**How to Use:**

**STEP 1: Enable AI Mode First**
```
☑ Check "Enable AI Mode"
```

**STEP 2: Enter Website URL**
```
1. Scroll to "🌐 Chat with Website" section
2. Enter URL in text box
   Example: https://en.wikipedia.org/wiki/Artificial_intelligence
3. Click "Index Website" button
```

**STEP 3: Wait for Indexing**
```
Progress indicators:
📄 Scraping content...
🔄 Creating embeddings...
💾 Storing in vector database...

Success message:
✅ Indexed 47 chunks from website! 🎈
```

**STEP 4: Ask Questions**
```
You: What is artificial intelligence?

RAG: [AI answer based on indexed content]

📚 View Sources (click to expand)
Source 1: "Artificial intelligence is the simulation..."
Source 2: "AI systems use machine learning algorithms..."
Source 3: "Applications include natural language..."
```

**Best Websites for RAG:**
```
✅ Wikipedia articles
✅ Documentation sites (Python docs, MDN)
✅ News articles
✅ Blog posts
✅ Educational content

❌ Avoid: Login-required sites, paywalls, dynamic content
```

**Managing Indexed Content:**
```
# To index new website:
1. Enter new URL
2. Click "Index Website"
   (Old content is replaced)

# To clear index:
1. Click "🗑️ Clear Index" button
2. Status returns to "No website indexed"
```

---

## **6. ADVANCED FEATURES**

### **6.1 Analytics Dashboard**

**Location:** Sidebar → "📊 Analytics"

**Metrics Displayed:**

| Metric | Description |
|--------|-------------|
| **💬 Messages** | Total messages exchanged |
| **⏱️ Duration** | Chat session length (minutes) |
| **😊 Positive** | % of positive messages |
| **😐 Neutral** | % of neutral messages |
| **😔 Negative** | % of negative messages |

**Sentiment Pie Chart:**
- Green slice: Positive messages
- Gray slice: Neutral messages
- Red slice: Negative messages

**Use Cases:**
- Track conversation mood
- Analyze chat patterns
- Monitor engagement

---

### **6.2 Chat Export**

**How to Export:**

1. Have a conversation (any length)
2. Scroll to sidebar bottom
3. Click "💾 Export Chat History" button
4. File downloads as `chat_YYYYMMDD_HHMMSS.json`

**Export Format:**
```json
{
  "user": "John",
  "start_time": "2026-05-16T14:30:25",
  "messages": [
    {
      "role": "user",
      "content": "Hello"
    },
    {
      "role": "assistant",
      "content": "Hello! How can I help you today?"
    }
  ],
  "sentiment_summary": {
    "positive": 5,
    "negative": 1,
    "neutral": 3
  }
}
```

**Uses:**
- Save important conversations
- Share chat history
- Analyze conversations later
- Keep records for research

---

### **6.3 Clear Chat**

**How to Clear:**
1. Click "🗑️ Clear Chat" button in sidebar
2. Confirm action (page refreshes)

**What Gets Cleared:**
✅ All messages  
✅ Analytics (reset to 0)  
✅ User name  
✅ Sentiment history  

**What Stays:**
✅ AI mode settings  
✅ Selected model  
✅ Temperature setting  
✅ Indexed website (RAG mode)  

---

### **6.4 Personalization**

**Name Recognition:**
```
You: My name is Sarah
Bot: Nice to meet you, Sarah! 👋 I'll remember your name.

[Later in conversation]
You: How are you?
Bot: Sarah, I'm doing great, thank you for asking!
```

**Supported Patterns:**
- "I am [Name]"
- "My name is [Name]"
- "Call me [Name]"
- "I'm [Name]"

---

## **7. TROUBLESHOOTING**

### **7.1 Common Issues & Solutions**

---

#### **ISSUE 1: "Ollama Not Running" Error**

**Symptoms:**
- Red warning in sidebar: "⚠️ Ollama Not Running"
- Cannot enable AI mode

**Solutions:**

**Solution A: Start Ollama Server**
```bash
# Open NEW terminal
# Run:
ollama serve

# Keep this terminal open
```

**Solution B: Restart Ollama**
```bash
# Windows:
taskkill /F /IM ollama.exe
ollama serve

# macOS/Linux:
killall ollama
ollama serve
```

**Solution C: Check Port**
```bash
# Verify Ollama is on port 11434:
curl http://localhost:11434/api/tags

# Should return JSON with models
```

---

#### **ISSUE 2: Slow AI Responses**

**Symptoms:**
- AI takes 30+ seconds to respond
- System feels sluggish

**Solutions:**

**Solution A: Use Faster Model**
```
1. Switch to gemma:2b (1.7 GB)
2. Response time: 5-10 seconds
```

**Solution B: Lower Temperature**
```
1. Move slider to 0.1-0.3
2. Faster generation
```

**Solution C: Close Other Apps**
```
- Close memory-intensive programs
- Free up RAM
- Check Task Manager (Ctrl+Shift+Esc)
```

---

#### **ISSUE 3: Website Indexing Fails**

**Symptoms:**
- "Scraping failed" error
- "Insufficient content extracted"

**Solutions:**

**Solution A: Check URL**
```
✅ Use https:// (not http://)
✅ Try Wikipedia or documentation sites
✅ Avoid paywalls or login-required sites
```

**Solution B: Check Internet**
```
- Verify internet connection
- Try opening URL in browser first
```

**Solution C: Try Different Website**
```
Known good URLs:
- https://en.wikipedia.org/wiki/Python_(programming_language)
- https://docs.python.org/3/tutorial/
- https://www.python.org/about/
```

---

#### **ISSUE 4: "ModuleNotFoundError"**

**Symptoms:**
```
ImportError: No module named 'langchain'
```

**Solutions:**

**Solution A: Reinstall Dependencies**
```bash
# Activate virtual environment first!
.venv\Scripts\Activate.ps1

# Reinstall:
pip install -r requirements.txt
```

**Solution B: Check Virtual Environment**
```bash
# Verify you're in virtual environment:
which python   # Should show .venv/Scripts/python

# If not, activate:
.venv\Scripts\Activate.ps1
```

---

#### **ISSUE 5: Streamlit Won't Start**

**Symptoms:**
```
streamlit: command not found
```

**Solutions:**

**Solution A: Install Streamlit**
```bash
pip install streamlit
```

**Solution B: Use Full Path**
```bash
python -m streamlit run simple_chatbot.py
```

**Solution C: Check PATH**
```bash
# Windows:
$env:Path

# Should include: C:\...\Python\Scripts
```

---

### **7.2 Performance Optimization**

**For Faster Responses:**

1. **Use Gemma 2B** (default)
   - 3x faster than LLaMA3
   - Still high quality

2. **Lower Temperature** (0.1-0.3)
   - Faster generation
   - More focused responses

3. **Reduce Context**
   - Code already optimized (last 2 messages)

4. **Close Background Apps**
   - Free up CPU and RAM

---

## **8. FAQs**

### **8.1 General Questions**

**Q: Is this really free?**  
A: Yes! 100% free. All software is open-source. No subscriptions.

**Q: Does it work offline?**  
A: Yes for chat modes. Internet only needed for:
- Initial installation
- Downloading AI models
- Web scraping (RAG mode)

**Q: Is my data private?**  
A: Completely! Everything runs locally. No data sent to external servers.

**Q: Can I use this on multiple computers?**  
A: Yes! Install on as many as you want.

**Q: How much does it cost to run?**  
A: Zero. Just electricity for your computer.

---

### **8.2 Technical Questions**

**Q: Which model should I use?**  
A: 
- **Gemma 2B** → Everyday use (fast)
- **LLaMA3** → Important queries (high quality)

**Q: Can I use GPU for faster responses?**  
A: Yes! Ollama auto-detects GPU. If you have NVIDIA GPU, responses will be much faster.

**Q: How long do AI models last?**  
A: Forever. Once downloaded, they're yours.

**Q: Can I add more AI models?**  
A: Yes! Run `ollama pull <model-name>`
Available: mistral, codellama, gemma, vicuna, etc.

**Q: How much storage do I need?**  
A: Minimum 10 GB for:
- Python + dependencies: 2 GB
- Gemma 2B: 1.7 GB
- LLaMA3: 4.7 GB
- ChromaDB + cache: 1-2 GB

---

### **8.3 Usage Questions**

**Q: How many messages can I send?**  
A: Unlimited! No rate limits.

**Q: Can I index multiple websites?**  
A: One at a time. Indexing new URL replaces old one.

**Q: How long does indexing take?**  
A: 30-90 seconds depending on website size.

**Q: Can I chat in other languages?**  
A: English works best. Other languages partially supported.

**Q: What's the best website type for RAG?**  
A: 
✅ Wikipedia
✅ Documentation  
✅ Blogs  
✅ News articles

---

## **9. GLOSSARY**

| Term | Definition |
|------|------------|
| **AI** | Artificial Intelligence |
| **Chatbot** | Software that simulates conversation |
| **ChromaDB** | Vector database for storing embeddings |
| **CPU** | Central Processing Unit (processor) |
| **Embedding** | Numerical representation of text |
| **FastEmbed** | Library for generating embeddings |
| **GPU** | Graphics Processing Unit (for acceleration) |
| **LangChain** | Framework for building AI applications |
| **LLM** | Large Language Model (AI model) |
| **LLaMA** | AI model developed by Meta |
| **Gemma** | AI model developed by Google |
| **Ollama** | Tool for running AI models locally |
| **RAG** | Retrieval-Augmented Generation |
| **Sentiment** | Emotional tone (positive/negative/neutral) |
| **Streamlit** | Web framework for building UIs |
| **Temperature** | Creativity setting (0.0 = focused, 1.0 = creative) |
| **Vector Database** | Database for semantic search |
| **Virtual Environment** | Isolated Python installation |

---

## **QUICK REFERENCE CARD**

### **Starting the Application:**
```bash
# Terminal 1 (Ollama Server):
ollama serve

# Terminal 2 (Chatbot):
.venv\Scripts\Activate.ps1
streamlit run simple_chatbot.py

# Browser:
http://localhost:8501
```

### **Keyboard Shortcuts:**
```
Ctrl + R      → Rerun Streamlit app
Ctrl + C      → Stop application (in terminal)
F5            → Refresh browser
Ctrl + L      → Focus chat input
```

### **Essential Commands:**
```bash
# Pull new AI model:
ollama pull <model-name>

# List downloaded models:
ollama list

# Update dependencies:
pip install -r requirements.txt --upgrade

# Check Ollama status:
curl http://localhost:11434/api/tags
```

---

## **GETTING HELP**

### **Support Resources:**

📧 **Email:** [Your Email]  
🐙 **GitHub Issues:** https://github.com/Pooja-lab-glitch/ChatBotProject/issues  
📖 **Documentation:** See project README.md  
💬 **Community:** [Your Discord/Forum if any]  

---

## **LICENSE**

This project is open-source under MIT License.
Free to use, modify, and distribute.

---

**END OF USER MANUAL**

---

**Last Updated:** May 16, 2026  
**Version:** 1.0.0  
**Author:** [Your Name]

