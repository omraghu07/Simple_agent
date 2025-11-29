# agent.py
import re
from typing import Optional

from tools import SearchTool
from memory import ShortTermMemory

# Optional LLM usage via LangChain
try:
    from langchain import OpenAI
    from langchain.chains import LLMChain
    from langchain.prompts import PromptTemplate
    LLM_AVAILABLE = True
except Exception:
    LLM_AVAILABLE = False


class SimpleAgent:
    def __init__(self, search_tool: SearchTool, memory: ShortTermMemory, llm_mode: bool = False):
        self.search_tool = search_tool
        self.memory = memory
        self.llm_mode = llm_mode and LLM_AVAILABLE

        if self.llm_mode:
            template = """
You are a helpful assistant. Use the short conversation history and the user message to reply briefly.

Conversation history:
{history}

User: {user}

Assistant:
"""
            self.prompt = PromptTemplate(input_variables=["history", "user"], template=template)
            self.llm = OpenAI(temperature=0.2)
            self.chain = LLMChain(llm=self.llm, prompt=self.prompt)

    def is_factual(self, text: str) -> bool:
        """Heuristic to detect if text is factual question.

        - if it starts with wh-words (who/what/when/where/why/how)
        - or mentions 'capital', 'speed', 'define', 'what is', etc.
        - or contains a question mark and is short
        """
        text_low = text.strip().lower()
        wh = re.match(r"^(who|what|when|where|why|how)\b", text_low)
        keywords = ["what is", "who is", "define", "capital", "speed of", "how many", "how much", "when is"]
        if wh:
            return True
        if any(k in text_low for k in keywords):
            return True
        if "?" in text_low:
            if len(text_low.split()) <= 12:
                return True
        return False

    def handle(self, session_id: str, user_message: str) -> dict:
        # Save user message to memory
        self.memory.append(session_id, "user", user_message)

        if self.is_factual(user_message):
            # use search tool
            answer = self.search_tool.search(user_message)
            if answer:
                self.memory.append(session_id, "assistant", answer)
                return {"type": "tool", "tool": "search", "answer": answer}
            # if not found, fallback to LLM or generic reply
            if self.llm_mode:
                history = self._format_history(session_id)
                res = self.chain.run({"history": history, "user": user_message})
                self.memory.append(session_id, "assistant", res)
                return {"type": "llm", "answer": res}
            fallback = "I'm not sure about that exact fact. I couldn't find it in my small knowledge base."
            self.memory.append(session_id, "assistant", fallback)
            return {"type": "fallback", "answer": fallback}
        else:
            # generative response or rule-based
            if self.llm_mode:
                history = self._format_history(session_id)
                res = self.chain.run({"history": history, "user": user_message})
                self.memory.append(session_id, "assistant", res)
                return {"type": "llm", "answer": res}
            # simple rule-based conversational reply
            reply = self._rule_based_reply(user_message)
            self.memory.append(session_id, "assistant", reply)
            return {"type": "chat", "answer": reply}

    def _format_history(self, session_id: str) -> str:
        items = self.memory.get(session_id)
        lines = []
        for it in items:
            lines.append(f"{it['role'].capitalize()}: {it['text']}")
        return "\n".join(lines)

    def _rule_based_reply(self, text: str) -> str:
        # ultra-simple patterns
        t = text.lower()
        if "hello" in t or "hi" in t:
            return "Hello! How can I help you today?"
        if "thank" in t:
            return "You're welcome! Anything else I can help with?"
        if "bye" in t or "goodbye" in t:
            return "Goodbye! Have a nice day."
        return "That's interesting — tell me more, or ask me a factual question like 'What is Python?'."
