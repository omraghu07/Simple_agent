# 🤖 Simple AI Agent — Starter Project  
A beginner-friendly project that teaches the fundamentals of **agentic AI** — including  
**reasoning**, **tool use**, and **short-term memory**, all wrapped inside a clean **FastAPI** backend.

This project implements:

- An **AI agent** that decides whether a question is factual or conversational  
- A **search tool** (dictionary-based) for factual questions  
- A **short-term memory system** that stores recent messages per session  
- A **FastAPI** `POST /chat` endpoint to interact with the agent  
- Optional LLM fallback using **LangChain + OpenAI**

Perfect for anyone who wants to understand the building blocks of **agents**, **tools**, and **memory**.

---

## 🚀 Features

### ✔ Intelligent Agent Logic
- Detects if a user message is **factual** (e.g., “What is Python?”)
- If factual → calls the **SearchTool**
- If not → generates a conversational reply  
- Optional: Use real LLM (OpenAI) by setting `LLM_MODE=True`

### ✔ Minimal Search Tool (Dictionary-Based)
- Uses `data.json`  
- Performs fuzzy matching  
- Returns short factual answers  

### ✔ Short-Term Memory
- Stores last **N messages** per session  
- Helps maintain context within a conversation  

### ✔ FastAPI Integration
- Clean REST API endpoint:  
