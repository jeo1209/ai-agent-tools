# 🤖 ZeroAgent — AI Agent with Tools

A multilingual AI agent that thinks, uses tools, and critiques its own answers automatically.

Built with **LangChain**, **LangGraph**, and **Groq API**.

---

## 📸 Screenshots

### Empty Interface
![UI](ui_empty.png)

### Thinking State
![Thinking](demo_thinking.png)

### High Confidence Answer (95%)
![Green](demo_green.png)

### Low Confidence Answer (0%) — Self-Critique triggered
![Red](demo_red.png)

---

## ✨ Features

- 🔍 **Web Search** — Searches the web in real-time using DuckDuckGo
- 🧮 **Calculator** — Evaluates mathematical expressions safely
- 📄 **File Reader** — Reads and analyzes local text files
- 🧠 **Self-Critique Loop** — After every answer, a second LLM call evaluates the response quality and assigns a confidence score. If the score is below 0.70, the agent retries automatically
- 🌍 **Multilingual** — Responds in the same language the user writes in (Arabic, English, French, and more)

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| LangChain | Agent framework & tools |
| LangGraph | Agent execution engine |
| Groq API | LLM inference (llama-3.1-8b-instant) |
| DuckDuckGo (ddgs) | Web search |
| Streamlit | Web UI |
| Python-dotenv | Environment variables |

---

## 📁 Project Structure
```
ai_agent_tools/
├── agent/
│   ├── __init__.py
│   ├── core.py        # Agent logic + Self-Critique Loop
│   └── tools.py       # Web Search, Calculator, File Reader
├── utils/
│   ├── __init__.py
│   └── logger.py      # Logging system
├── app.py             # Streamlit UI
├── main.py            # Terminal interface
├── .env               # API Keys
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/jeo1209/ai_agent_tools.git
cd ai_agent_tools
```

### 2. Create conda environment
```bash
conda create -n agent_tools python=3.11 -y
conda activate agent_tools
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
Add your Groq API key in `.env`:
```
GROQ_API_KEY=your_groq_api_key_here
```

### 5. Run the app
```bash
streamlit run app.py
```

---

## 💡 The Self-Critique Trick

Most AI agents just answer and stop. ZeroAgent goes one step further:

1. Agent answers the question
2. A **second LLM call** evaluates the answer quality (0.0 → 1.0)
3. If score < 0.70 → Agent **retries automatically** with a better prompt
4. Final confidence score is displayed in the UI

This makes ZeroAgent more reliable and self-aware than a standard agent.

---

## 👤 Author

[Yousif Milad](https://github.com/jeo1209) — ML Engineer & AI Developer