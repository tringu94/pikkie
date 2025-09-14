from typing import Protocol, List, Dict, Any

class Provider(Protocol):
    def search(self, normalized_query: Dict[str, Any]) -> List[Dict[str, Any]]: ...
