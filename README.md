# 🤖 Persona Adaptive Support Agent

An AI-powered intelligent customer support system that adapts responses based on user persona and automatically escalates high-risk cases to human executives.
## 🔗 Live & Related Links
- *Live Application:*https://persona-support-agent-cas6antvk4jlgmwuqhlzji.streamlit.app/

🚀 Built with:
- Groq (LLM)
- Cohere (Knowledge Embeddings)
- Streamlit (Web UI)
- Python

---

## 🌐 Live Demo

🔗 **Streamlit App:**  
https://YOUR-STREAMLIT-LINK.streamlit.app

---

## 🧠 Key Features

### 🔍 Persona Detection
- Detects customer tone (Frustrated, Neutral, etc.)
- Adapts response style automatically

### 📚 Knowledge Base Retrieval
- Embedding-based semantic search
- Context-aware answers

### 🚨 Intelligent Escalation
- Detects high-risk keywords (refund, lawsuit, legal, etc.)
- Generates ticket automatically
- Stores ticket in JSON
- Transfers case to human executive

### 💬 Streamlit Web Interface
- Clean conversational UI
- Real-time AI responses
- Production-ready deployment

---

## 🏗️ Project Architecture
persona-support-agent/
│
├── app.py # Streamlit UI
├── main.py # CLI version
├── persona.py # Persona detection (Groq)
├── kb.py # Knowledge retrieval (Cohere)
├── response.py # AI response generation
├── escalation.py # Escalation logic
├── tickets.json # Auto-generated tickets
└── .gitignore

---

## ⚙️ How It Works

1. User sends a message  
2. System detects persona  
3. Retrieves relevant knowledge  
4. Generates adaptive response  
5. If risk detected → Escalation triggered  

---


