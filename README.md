# 🌍 AI Country Information Agent

## Live : https://country-information-agent-9ydusoqycfwnkbnzpmluit.streamlit.app/

## 📌 Project Overview

The AI Country Information Agent is a beginner-level Agentic AI project developed using Python. It uses an LLM through OpenRouter with tool/function calling to retrieve real-time country information from an external API.

The agent understands natural language queries, decides when to invoke a tool, fetches structured country data, and generates a user-friendly response.

---

## 🚀 Features

- 🌍 Natural language country queries
- 🤖 OpenRouter LLM integration
- 🔧 Tool / Function Calling
- 🌐 External Country API integration
- 💬 Conversation memory
- 🖥️ Streamlit User Interface
- 📦 Modular Python architecture

---

## 🛠️ Tech Stack

- Python
- Streamlit
- OpenRouter API
- API Ninjas Country API
- Requests
- Python-dotenv

---

## 📂 Project Structure

```
country_info/
│
├── app.py               # Streamlit UI
├── main.py              # Agent logic
├── tools.py             # Country information tool
├── prompts.py           # System prompt
├── memory.py            # Conversation memory
├── memory.json          # Stored conversations
├── requirements.txt
├── .env
└── README.md
```

---

## ⚙️ How It Works

```
User
   │
   ▼
OpenRouter LLM
   │
   ▼
Tool Calling
   │
   ▼
country_info()
   │
   ▼
API Ninjas Country API
   │
   ▼
Country Information
   │
   ▼
OpenRouter LLM
   │
   ▼
Final Response
```

---

## ▶️ Installation

Clone the repository

```bash
git clone https://github.com/your-username/AI-Country-Information-Agent.git
```

Move into the project folder

```bash
cd AI-Country-Information-Agent
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
OPENROUTER_API_KEY=your_openrouter_api_key
COUNTRY_API_KEY=your_api_ninjas_api_key
```

Run the Streamlit application

```bash
streamlit run app.py
```

---

## 💬 Sample Queries

- Tell me about India
- Tell me about Japan
- Tell me about Australia
- What is the capital of France?
- Give details about Canada

---

## 📸 Sample Output

```
Country: India
Capital: New Delhi
Region: Southern Asia
Population: 1,380,004,000
Currency: INR (Indian Rupee)
ISO Code: IN
```

---

## 📚 Learning Outcomes

- Agentic AI
- Function Calling
- Tool Calling
- Prompt Engineering
- REST API Integration
- OpenRouter API
- Conversation Memory
- Streamlit UI

---

## 👩‍💻 Author

**Ashmitha S V**

B.E. Computer Science and Engineering

Sri Ramakrishna Engineering College

2027 Batch
