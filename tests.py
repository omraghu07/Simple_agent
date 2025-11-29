# tests.py
from tools import SearchTool
from memory import ShortTermMemory
from agent import SimpleAgent

def test_search_tool():
    t = SearchTool("data.json")
    assert "Python" in t.search("what is python")

def test_agent_factual_found():
    t = SearchTool("data.json")
    m = ShortTermMemory()
    a = SimpleAgent(t, m, llm_mode=False)
    res = a.handle("sess-test", "What is Python?")
    assert res["type"] == "tool"
    assert "Python" in res["answer"]

def test_agent_conversation():
    t = SearchTool("data.json")
    m = ShortTermMemory()
    a = SimpleAgent(t, m, llm_mode=False)
    res = a.handle("sess-test", "Hello")
    assert res["type"] == "chat"
