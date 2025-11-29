# tools.py
import json
from pathlib import Path
from typing import Optional

class SearchTool:
    """A tiny dictionary-based search tool.

    - loads question -> answer pairs from a JSON file
    - performs simple fuzzy matching (lowercase + substring)
    - returns a short answer or None when not found
    """

    def __init__(self, data_path: str | Path):
        self.data_path = Path(data_path)
        self._load()

    def _load(self):
        if self.data_path.exists():
            with open(self.data_path, "r", encoding="utf-8") as f:
                self.db = {k.strip().lower(): v for k, v in json.load(f).items()}
        else:
            self.db = {}

    def search(self, query: str) -> Optional[str]:
        q = query.strip().lower()
        # direct match
        if q in self.db:
            return self.db[q]
        # substring match (naive)
        for k, v in self.db.items():
            if k in q or q in k:
                return v
        # token overlap match
        tokens = set(q.split())
        best = None
        best_score = 0
        for k, v in self.db.items():
            score = len(tokens.intersection(set(k.split())))
            if score > best_score:
                best_score = score
                best = v
        if best_score >= 1:
            return best
        return None

# Example:
# if __name__ == "__main__":
#     t = SearchTool("data.json")
#     print(t.search("What is Python?"))
