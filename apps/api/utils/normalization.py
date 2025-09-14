from typing import Dict, Any, List

def normalize_products(raw_products: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    # For MVP skeleton, pass-through with minimal cleanup
    normd = []
    for p in raw_products:
        p = dict(p)
        p['offers'] = p.get('offers', []) or []
        normd.append(p)
    return normd
