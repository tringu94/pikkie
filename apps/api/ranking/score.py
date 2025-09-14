from typing import Dict, Any
def price_position(price: int, peers: list[int]) -> float:
    if not peers:
        return 0.0
    mn, mx = min(peers), max(peers)
    if mx == mn:
        return 1.0
    # lower is better → invert to [0..1] where 1 is best price
    return 1.0 - ((price - mn) / (mx - mn))

def attribute_fit(product: Dict[str, Any], attrs: Dict[str, Any]) -> float:
    # naive: count matching scalar keys in specs
    specs = product.get("specs", {}) or {}
    score = 0
    total = 0
    for k, v in attrs.items():
        total += 1
        if str(specs.get(k, "")).lower() == str(v).lower():
            score += 1
    return score / total if total else 0.5  # neutral if none provided

def retailer_trust(retailer: str) -> float:
    trust = {
        "Amazon": 0.9, "Best Buy": 0.9, "Walmart": 0.85, "Target": 0.85,
        "BackMarket": 0.8, "IndieGear": 0.7
    }
    return trust.get(retailer, 0.6)

def availability_score(av: str) -> float:
    if not av: return 0.4
    av = av.lower()
    if "in stock" in av: return 0.9
    if "pickup" in av: return 0.8
    if "online" in av: return 0.7
    return 0.5

def sentiment_quality(avg: float|None, count: int|None) -> float:
    if avg is None or count is None: return 0.5
    return min(1.0, (avg/5.0) * (1 + min(count, 200)/400))  # crude weight
