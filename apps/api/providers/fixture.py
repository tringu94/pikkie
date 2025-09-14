import json, os
from typing import List, Dict, Any

FIXTURE_MAP = {
    "tv": "tv.json",
    "laptop": "laptop.json",
    "backpack": "backpack.json",
}

def load_fixture(category: str) -> Dict[str, Any]:
    base = os.path.join(os.path.dirname(__file__), "..", "fixtures")
    fname = FIXTURE_MAP.get(category, None)
    if not fname:
        # default to backpack for generic demo
        fname = "backpack.json"
    path = os.path.join(base, fname)
    with open(path, "r") as f:
        return json.load(f)

class FixtureProvider:
    def search(self, normalized_query: Dict[str, Any]) -> List[Dict[str, Any]]:
        cat = normalized_query.get("category", "generic")
        data = load_fixture(cat if cat in FIXTURE_MAP else "backpack")
        return data.get("products", [])
