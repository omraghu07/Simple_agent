# memory.py
from collections import deque
from typing import Deque, Dict, List

class ShortTermMemory:
    """Memory stores the last n messages per session_id.

    This is extremely small-scale and in-memory — fine for demos.
    """

    def __init__(self, max_messages: int = 10):
        self.max_messages = max_messages
        self._store: Dict[str, Deque[dict]] = {}

    def append(self, session_id: str, role: str, text: str):
        if session_id not in self._store:
            self._store[session_id] = deque(maxlen=self.max_messages)
        self._store[session_id].append({"role": role, "text": text})

    def get(self, session_id: str) -> List[dict]:
        return list(self._store.get(session_id, []))

    def clear(self, session_id: str):
        if session_id in self._store:
            del self._store[session_id]
