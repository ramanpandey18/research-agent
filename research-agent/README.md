# 🔬 Multi-Agent Research Assistant

An agentic AI system that autonomously researches any topic using a
3-agent pipeline: **Planner → Researcher → Writer**

![Demo](https://img.shields.io/badge/Status-Live-brightgreen)
![Stack](https://img.shields.io/badge/Stack-LangGraph%20%7C%20Groq%20%7C%20FastAPI%20%7C%20React-blue)
![Free](https://img.shields.io/badge/Cost-100%25%20Free-orange)

## 🎯 What It Does

User types a research query → 3 specialized AI agents collaborate:

```
[Planner Agent]     Breaks query into 3 focused sub-questions
       ↓
[Researcher Agent]  DuckDuckGo search + LLM summarization per question
       ↓
[Writer Agent]      Synthesizes everything into a structured report
       ↓
    Markdown Report with sections, findings, and analysis
```

## 🛠 Tech Stack

| Layer | Technology | Cost |
|-------|-----------|------|
| LLM | Groq API — LLaMA 3.3 70B | Free |
| Agent Orchestration | LangGraph StateGraph | Free |
| Web Search | DuckDuckGo (no API key) | Free |
| Backend | FastAPI + Uvicorn | Free |
| Frontend | React + Vite | Free |
| Deploy | Hugging Face Spaces | Free |

## 🚀 Run Locally

### Prerequisites
- Python 3.9+
- Node.js 18+
- Free Groq API key from [console.groq.com](https://console.groq.com)

### Backend
```bash
cd backend
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Create .env in root folder
echo "GROQ_API_KEY=your_key_here" > ../.env

uvicorn main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Open **http://localhost:5173**

## 📁 Project Structure

```
research-agent/
├── backend/
│   ├── agents/
│   │   ├── planner.py       # Agent 1: breaks query into sub-questions
│   │   ├── researcher.py    # Agent 2: web search + summarization
│   │   └── writer.py        # Agent 3: final report synthesis
│   ├── graph.py             # LangGraph StateGraph wiring
│   ├── main.py              # FastAPI endpoints
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── App.jsx          # Main React component
│       └── App.css          # Styling
├── .env                     # GROQ_API_KEY (not committed)
└── README.md
```

## 💡 Key Concepts

- **Agentic AI** — autonomous agents that plan, search, and write
- **LangGraph StateGraph** — shared state flows between agents
- **Tool Use** — agents use DuckDuckGo as a real-time search tool
- **RAG-like pipeline** — retrieve → augment → generate