# 🤖 AI Query Assistant – LLM API Integration

A conversational AI chatbot web application built with **Python, Flask, LangChain, and Google Gemini API**. The assistant maintains **conversation memory** across multiple messages, allowing for context-aware, multi-turn conversations.

---

## ✨ Features

- 💬 **Multi-turn conversation with memory** – the AI remembers the full chat history using LangChain's `ConversationBufferMemory`
- 🔗 **REST API backend** – clean JSON API built with Flask (`POST /api/chat`, `POST /api/clear`)
- 🎨 **Clean responsive UI** – real-time chat interface with typing indicator and message bubbles
- 🧠 **Powered by Gemini 1.5 Flash** – fast and free Google LLM via LangChain abstraction layer
- 🔒 **Secure API key handling** – environment variables via `.env`, never committed to Git

---

## 🏗️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3.10+, Flask 3.0 |
| LLM Framework | LangChain 0.3 |
| AI Model | Google Gemini 1.5 Flash |
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| API Style | RESTful JSON API |
| Deployment | Azure App Service / Render / Local |

---

## 📁 Project Structure

```
ai-query-assistant/
├── app.py              # Flask server + REST API routes
├── chat_engine.py      # LangChain memory + Gemini LLM logic
├── requirements.txt    # Python dependencies
├── .env                # API key (not committed to Git)
├── .gitignore          # Excludes .env and venv
├── README.md           # This file
└── templates/
    └── index.html      # Chat UI (served by Flask)
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10 or higher
- A free Google Gemini API key → [Get one here](https://aistudio.google.com/app/apikey)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/ai-query-assistant.git
cd ai-query-assistant

# 2. Create and activate virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create your .env file
echo GOOGLE_API_KEY=your_api_key_here > .env

# 5. Run the application
python app.py
```

### Access the App
Open your browser and go to: **http://localhost:5000**

---

## 🔌 REST API Reference

### Send a Message
```
POST /api/chat
Content-Type: application/json

Request:
{
  "message": "What is machine learning?"
}

Response (200 OK):
{
  "response": "Machine learning is a subset of AI..."
}
```

### Clear Conversation History
```
POST /api/clear

Response (200 OK):
{
  "message": "Conversation cleared successfully"
}
```

---

## 🧠 How the Memory Works

LangChain's `ConversationBufferMemory` stores every message (user + AI) in a running list. Each time you send a new message, the **entire conversation history** is included in the prompt sent to Gemini — this is what gives the AI "memory". 

```
Turn 1:  User: "My name is Shambhavi"
         AI:   "Nice to meet you, Shambhavi!"

Turn 2:  User: "What's my name?"
         AI:   "Your name is Shambhavi!"  ← remembers from Turn 1
```

---

## 🔮 Future Improvements
- [ ] Add user session management (multiple users, separate memory)
- [ ] Integrate document upload (PDF Q&A using RAG)
- [ ] Add conversation history persistence (database)
- [ ] Deploy to Azure App Service with CI/CD pipeline

---

## 👩‍💻 Author
**Shambhavi Singh**  
[LinkedIn](https://www.linkedin.com/in/shambhavi-singh2023) · [GitHub](https://github.com/ShambhaviSingh16) · [Portfolio](https://shambhavisingh.vercel.app/)