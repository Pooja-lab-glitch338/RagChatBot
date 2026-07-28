# SCREENSHOT CAPTURE GUIDE

---

# **COMPREHENSIVE SCREENSHOT DOCUMENTATION**
## **Local-RAG Web Intel ChatBot**

---

**Purpose:** This guide provides instructions for capturing high-quality screenshots for your MCA project report.

**Tools Required:**
- Windows Snipping Tool (Win + Shift + S)
- Or: Alt + PrtScn (Active window)
- Image editor (Paint / Photoshop) for annotations

---

## **SCREENSHOT CHECKLIST**

### **✅ Screenshots to Capture**

```
□ SS-001: Welcome Screen
□ SS-002: Rule-Based Chat Demo
□ SS-003: Sentiment Analysis Display
□ SS-004: AI Mode - Ollama Connected
□ SS-005: AI Mode - Model Selection
□ SS-006: AI Mode - Conversation Example
□ SS-007: Temperature Control
□ SS-008: RAG Mode - URL Input
□ SS-009: RAG Mode - Website Indexing
□ SS-010: RAG Mode - Q&A with Sources
□ SS-011: Analytics Dashboard
□ SS-012: Chat Export Feature
□ SS-013: Error Handling Example
□ SS-014: Clear Chat Function
□ SS-015: Multi-Message Conversation
```

---

## **DETAILED SCREENSHOT INSTRUCTIONS**

---

### **SCREENSHOT 1: WELCOME SCREEN**

**File Name:** `01_welcome_screen.png`

**Purpose:** Show initial landing page

**Steps to Capture:**
1. Open http://localhost:8501 in browser
2. Wait for page to fully load
3. Ensure NO messages in chat
4. Ensure sidebar is visible
5. Press Win + Shift + S
6. Select entire browser window
7. Save as `01_welcome_screen.png`

**What Should Be Visible:**
```
✅ Header: "🤖 Advanced ChatBot"
✅ Welcome message from bot
✅ Sidebar with settings
✅ Empty chat input box
✅ "Type your message here..." placeholder
```

**Annotations to Add:**
- Circle the welcome message
- Arrow pointing to chat input
- Label: "Initial Screen"

---

### **SCREENSHOT 2: RULE-BASED CHAT DEMO**

**File Name:** `02_rule_based_chat.png`

**Purpose:** Demonstrate basic chatbot functionality

**Conversation to Have Before Screenshot:**
```
User: Hello
Bot: [Greeting response]
User: My name is John
Bot: Nice to meet you, John!
User: Tell me a joke
Bot: [Programming joke]
User: How are you?
Bot: [Status response]
```

**Steps:**
1. Have the above conversation
2. Ensure all messages visible (scroll if needed)
3. Capture full chat area
4. Save as `02_rule_based_chat.png`

**Annotations:**
- Highlight user name recognition
- Circle the joke response
- Label: "Rule-Based Mode"

---

### **SCREENSHOT 3: SENTIMENT ANALYSIS DISPLAY**

**File Name:** `03_sentiment_analysis.png`

**Purpose:** Show sentiment tracking

**Before Capture:**
1. Send mix of positive and negative messages
2. Scroll to sidebar analytics section
3. Ensure pie chart is visible

**What Should Be Visible:**
```
✅ "📊 Analytics" section
✅ Message count
✅ Duration
✅ Sentiment percentages (😊/😐/😔)
✅ Pie chart colors (green/gray/red)
```

**Annotations:**
- Highlight sentiment percentages
- Arrow to pie chart
- Label: "Real-time Sentiment Analysis"

---

### **SCREENSHOT 4: AI MODE - OLLAMA CONNECTED**

**File Name:** `04_ai_mode_connected.png`

**Purpose:** Show Ollama integration status

**Steps:**
1. Ensure Ollama is running
2. Scroll to sidebar "🤖 AI Settings"
3. Check "Enable AI Mode" if not checked
4. Capture sidebar section showing:
   - "✅ Ollama Connected" (green)
   - Model dropdown
   - Temperature slider

**Annotations:**
- Circle "✅ Ollama Connected"
- Highlight "Enable AI Mode" checkbox
- Label: "AI Integration Active"

---

### **SCREENSHOT 5: AI MODE - MODEL SELECTION**

**File Name:** `05_model_selection.png`

**Purpose:** Show multi-model support

**Steps:**
1. Click on "AI Model" dropdown
2. Capture dropdown showing all models:
   - gemma:2b
   - llama3
   - mistral (if available)
   - codellama (if available)

**Annotations:**
- Arrow pointing to dropdown
- Highlight selected model
- Label: "Multiple AI Models Supported"

---

### **SCREENSHOT 6: AI MODE - CONVERSATION EXAMPLE**

**File Name:** `06_ai_conversation.png`

**Purpose:** Demonstrate intelligent AI responses

**Conversation:**
```
User: What is Python?
[Wait for AI response - should be intelligent]

User: Explain machine learning in simple terms
[Wait for AI response]

User: Write a haiku about coding
[Wait for creative response]
```

**Steps:**
1. Have above conversation with AI mode enabled
2. Ensure "gemma:2b" is selected
3. Capture full conversation
4. Include sidebar showing "🧠 AI Ready: gemma:2b"

**Annotations:**
- Highlight AI-generated responses
- Circle "🧠 AI Ready" status
- Label: "AI-Powered Responses"

---

### **SCREENSHOT 7: TEMPERATURE CONTROL**

**File Name:** `07_temperature_control.png`

**Purpose:** Show creativity adjustment

**Steps:**
1. Focus on sidebar
2. Show temperature slider clearly
3. Capture with slider at different positions (take 2 screenshots):
   - `07a_temp_low.png` (0.1)
   - `07b_temp_high.png` (0.9)

**Annotations:**
- Arrow to slider
- Label values (0.0 = Focused, 1.0 = Creative)
- Note: "Adjustable Response Creativity"

---

### **SCREENSHOT 8: RAG MODE - URL INPUT**

**File Name:** `08_rag_url_input.png`

**Purpose:** Show RAG mode interface

**Steps:**
1. Scroll to "🌐 Chat with Website" section
2. Enter URL: `https://en.wikipedia.org/wiki/Python_(programming_language)`
3. DO NOT click "Index Website" yet
4. Capture showing:
   - URL input field with text
   - "Index Website" button
   - Warning: "⚠️ AI mode required for RAG" (if AI disabled)

**Annotations:**
- Highlight URL input field
- Arrow to "Index Website" button
- Label: "RAG Mode - URL Input"

---

### **SCREENSHOT 9: RAG MODE - WEBSITE INDEXING**

**File Name:** `09_website_indexing.png`

**Purpose:** Show processing stages

**Steps:**
1. Click "Index Website" button
2. **QUICKLY** capture the processing message:
   - "📄 Scraping content..."
   - OR "🔄 Creating embeddings..."
   - OR "💾 Storing in vector database..."

3. Then capture success screen:
   - "✅ Indexed 47 chunks from website!"
   - Balloons 🎈
   - Status in sidebar showing indexed URL

**Take 2 Screenshots:**
- `09a_indexing_progress.png` (during processing)
- `09b_indexing_success.png` (completion)

**Annotations:**
- Highlight progress message
- Circle success message
- Label: "RAG Indexing Process"

---

### **SCREENSHOT 10: RAG MODE - Q&A WITH SOURCES**

**File Name:** `10_rag_qa_sources.png`

**Purpose:** Show knowledge-grounded responses

**After indexing Python Wikipedia:**
```
User: What is Python used for?
[Wait for RAG response with sources]

User: Who created Python?
[Wait for response]
```

**Steps:**
1. Ask questions about indexed content
2. Wait for response with sources
3. Click "📚 View Sources" expander to open it
4. Capture showing:
   - User question
   - AI answer
   - Expanded sources section with citations

**Annotations:**
- Highlight the answer
- Circle "📚 View Sources" section
- Draw box around source snippets
- Label: "RAG with Source Citations"

---

### **SCREENSHOT 11: ANALYTICS DASHBOARD**

**File Name:** `11_analytics_dashboard.png`

**Purpose:** Show conversation metrics

**Preparation:**
1. Have a longer conversation (15+ messages)
2. Mix sentiments (positive/negative/neutral)
3. Wait at least 5 minutes

**Steps:**
1. Scroll to sidebar "📊 Analytics" section
2. Capture showing:
   - Message count (15+)
   - Duration (5+ min)
   - Sentiment percentages
   - Pie chart

**Annotations:**
- Highlight each metric
- Circle pie chart
- Label: "Real-Time Analytics"

---

### **SCREENSHOT 12: CHAT EXPORT FEATURE**

**File Name:** `12_chat_export.png`

**Purpose:** Show export functionality

**Steps:**
1. After having conversation
2. Scroll to sidebar bottom
3. Capture showing "💾 Export Chat History" button
4. Click button (optional: show file download notification)

**Take 2 Screenshots:**
- `12a_export_button.png` (before click)
- `12b_exported_json.png` (opened JSON file in notepad)

**Annotations:**
- Arrow to export button
- Show JSON structure
- Label: "Chat Export to JSON"

---

### **SCREENSHOT 13: ERROR HANDLING EXAMPLE**

**File Name:** `13_error_handling.png`

**Purpose:** Demonstrate graceful error handling

**Steps to Trigger Errors:**

**Option 1: Invalid URL**
```
1. In RAG section, enter "not-a-url"
2. Click "Index Website"
3. Capture error message
```

**Option 2: Ollama Not Running**
```
1. Stop Ollama server
2. Enable AI mode
3. Capture "⚠️ Ollama Not Running" message
```

**Annotations:**
- Highlight error message (red box)
- Circle error icon (⚠️ or ❌)
- Label: "User-Friendly Error Messages"

---

### **SCREENSHOT 14: CLEAR CHAT FUNCTION**

**File Name:** `14_clear_chat.png`

**Purpose:** Show conversation reset

**Take 2 Screenshots:**

**Before:**
1. Have conversation with 10+ messages
2. Capture: `14a_before_clear.png`

**After:**
1. Click "🗑️ Clear Chat" button
2. Capture empty chat: `14b_after_clear.png`

**Annotations:**
- Highlight "Clear" button
- Show reset analytics (0 messages, 0%)
- Label: "Clear Conversation"

---

### **SCREENSHOT 15: MULTI-MESSAGE CONVERSATION**

**File Name:** `15_full_conversation.png`

**Purpose:** Show complete interaction flow

**Recommended Conversation:**
```
1. User: Hello
2. Bot: [Greeting]
3. User: My name is Alex
4. Bot: [Name recognition]
5. User: Enable AI mode
6. [Enable AI in sidebar]
7. User: What is artificial intelligence?
8. Bot: [AI response]
9. User: [Index Wikipedia AI page]
10. Bot: [Success message]
11. User: What are the applications of AI?
12. Bot: [RAG response with sources]
```

**Steps:**
1. Have the complete workflow conversation
2. Scroll to show as many messages as possible
3. Capture full screen

**Annotations:**
- Number the conversation flow (1, 2, 3...)
- Highlight mode transitions
- Label: "Complete Workflow Demo"

---

## **SCREENSHOT QUALITY GUIDELINES**

### **✅ Do's:**

1. **Resolution:** Minimum 1920x1080 (Full HD)
2. **Format:** PNG (not JPG - better quality)
3. **Clarity:** Clear text, no blur
4. **Full Screen:** Maximize browser window
5. **Clean Background:** Close unnecessary windows
6. **Proper Lighting:** If photographing screen, good lighting
7. **No Personal Info:** Remove any personal details

### **❌ Don'ts:**

1. **Don't** use phone camera (use screenshot tools)
2. **Don't** include desktop clutter
3. **Don't** leave browser tabs/bookmarks visible
4. **Don't** use low resolution
5. **Don't** crop too tightly (leave context)
6. **Don't** use busy wallpapers

---

## **ANNOTATION GUIDELINES**

### **Tools for Annotation:**
- Windows Paint
- Microsoft PowerPoint
- GIMP (free)
- Photoshop (if available)

### **Annotation Elements:**

**1. Arrows:**
```
- Color: Red or Blue
- Thickness: 3-5px
- Style: Solid with arrowhead
- Use: Point to specific features
```

**2. Boxes/Circles:**
```
- Color: Red (for highlights)
- Thickness: 2-3px
- Fill: Transparent or 20% opacity
- Use: Highlight important areas
```

**3. Text Labels:**
```
- Font: Arial or Calibri
- Size: 14-18pt
- Color: White text with black border
- Position: Outside main content
```

**4. Numbering:**
```
- Circle numbers: ①②③
- Or square boxes: [1][2][3]
- Use for step-by-step guides
```

---

## **ORGANIZATION**

### **Folder Structure:**
```
ChatBotProject/
├── screenshots/
│   ├── 01_welcome_screen.png
│   ├── 02_rule_based_chat.png
│   ├── 03_sentiment_analysis.png
│   ├── 04_ai_mode_connected.png
│   ├── 05_model_selection.png
│   ├── 06_ai_conversation.png
│   ├── 07a_temp_low.png
│   ├── 07b_temp_high.png
│   ├── 08_rag_url_input.png
│   ├── 09a_indexing_progress.png
│   ├── 09b_indexing_success.png
│   ├── 10_rag_qa_sources.png
│   ├── 11_analytics_dashboard.png
│   ├── 12a_export_button.png
│   ├── 12b_exported_json.png
│   ├── 13_error_handling.png
│   ├── 14a_before_clear.png
│   ├── 14b_after_clear.png
│   ├── 15_full_conversation.png
│   └── annotated/
│       ├── 01_welcome_screen_annotated.png
│       ├── 02_rule_based_chat_annotated.png
│       └── ... (all annotated versions)
```

---

## **SCREENSHOT USAGE IN REPORT**

### **Integration in Project Report:**

**Chapter 8: Results and Discussion**

```markdown
**Figure 8.1: Welcome Screen**
[Insert: 01_welcome_screen_annotated.png]
*Caption: Initial landing page showing welcome message and chat interface*

**Figure 8.2: Rule-Based Chat Demonstration**
[Insert: 02_rule_based_chat_annotated.png]
*Caption: Pattern-matching responses with name personalization*

**Figure 8.3: Sentiment Analysis**
[Insert: 03_sentiment_analysis_annotated.png]
*Caption: Real-time sentiment tracking with visual pie chart*

... (continue for all screenshots)
```

---

## **CHECKLIST BEFORE SUBMISSION**

### **Quality Check:**
```
□ All 15+ screenshots captured
□ All screenshots in PNG format
□ Minimum 1920x1080 resolution
□ No personal information visible
□ Proper file naming convention
□ Organized in folders
□ Annotations clear and professional
□ Screenshots match report captions
□ All features documented
□ Both raw and annotated versions saved
```

---

## **QUICK CAPTURE SCRIPT**

**Windows PowerShell Script to Organize:**

```powershell
# Create screenshot folders
New-Item -Path "screenshots" -ItemType Directory -Force
New-Item -Path "screenshots/raw" -ItemType Directory -Force
New-Item -Path "screenshots/annotated" -ItemType Directory -Force

Write-Host "✅ Screenshot folders created!"
Write-Host "📸 Ready to capture screenshots"
Write-Host ""
Write-Host "Instructions:"
Write-Host "1. Save raw screenshots to screenshots/raw/"
Write-Host "2. After annotation, save to screenshots/annotated/"
Write-Host "3. Use naming: 01_description.png, 02_description.png, etc."
```

---

## **TIME ESTIMATE**

**Total Time Required:** 2-3 hours

- **Preparation:** 30 min (setup, test features)
- **Capture:** 60 min (all screenshots)
- **Annotation:** 60 min (add labels, arrows)
- **Organization:** 30 min (rename, organize)

---

## **TIPS FOR SUCCESS**

1. **Test First:** Run through all features before screenshotting
2. **Batch Capture:** Do all captures in one session for consistency
3. **Use Checklist:** Mark off each screenshot as captured
4. **Backup:** Keep raw versions before annotation
5. **Review:** Check each screenshot for clarity before moving on
6. **Consistency:** Use same browser zoom level (100%) for all
7. **Lighting:** Consistent screen brightness
8. **Focus:** Close distracting browser tabs

---

**END OF SCREENSHOT GUIDE**

---

**Happy Capturing! 📸**

