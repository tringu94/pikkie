from typing import List, Dict, Any
def dedupe(products: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    # naive: by (brand, model) tuple
    seen = set()
    out = []
    for p in products:
        key = (p.get('brand'), p.get('model'))
        if key in seen: 
            continue
        seen.add(key)
        out.append(p)
    return out
