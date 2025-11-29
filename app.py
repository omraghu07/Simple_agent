# app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pathlib import Path
from typing import Optional

from tools import SearchTool
from memory import ShortTermMemory
from agent import SimpleAgent

# CONFIG
DATA_PATH = Path(__file__).parent / "data.json"
MEMORY_SIZE = 12
LLM_MODE = False  # set True if you configured OPENAI and want LLM replies via LangChain

app = FastAPI(title="Simple Agent API")

search_tool = SearchTool(DATA_PATH)
memory = ShortTermMemory(max_messages=MEMORY_SIZE)
agent = SimpleAgent(search_tool=search_tool, memory=memory, llm_mode=LLM_MODE)

class ChatRequest(BaseModel):
    session_id: str
    message: str

class ChatResponse(BaseModel):
    type: str
    answer: str
    session_history: Optional[list] = None

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    if not req.session_id or not req.message:
        raise HTTPException(status_code=400, detail="session_id and message are required")
    result = agent.handle(req.session_id, req.message)
    history = memory.get(req.session_id)
    return {"type": result.get("type"), "answer": result.get("answer"), "session_history": history}

@app.get("/health")
async def health():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
