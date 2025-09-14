from typing import List, Dict, Any, Tuple
from .score import price_position, attribute_fit, retailer_trust, availability_score

def compute_score(prod: Dict[str, Any], attrs: Dict[str, Any], peer_prices: List[int]) -> Tuple[float, str]:
    prices = [o.get("priceCents", 0) for o in prod.get("offers", [])]
    if not prices:
        prices = [0]
    best_offer = min(prod.get("offers", []), key=lambda o: o.get("priceCents", 10**9), default=None)
    price = best_offer.get("priceCents", 0) if best_offer else 0

    w_attr, w_price, w_trust, w_avail, w_review = 0.35, 0.35, 0.1, 0.1, 0.1
    attr_s = attribute_fit(prod, attrs)
    price_s = price_position(price, peer_prices)
    trust_s = retailer_trust(best_offer.get("retailer", "")) if best_offer else 0.6
    avail_s = availability_score(best_offer.get("availability", "")) if best_offer else 0.5
    review_s = 0.6  # placeholder until wired

    score = w_attr*attr_s + w_price*price_s + w_trust*trust_s + w_avail*avail_s + w_review*review_s

    why = f"spec_fit={attr_s:.2f}, price_rank={price_s:.2f}, retailer_trust={trust_s:.2f}, availability={avail_s:.2f}"
    return score, why

def compose_top5(products: List[Dict[str, Any]], attrs: Dict[str, Any]) -> Tuple[List[Dict[str, Any]], Dict[str, str]]:
    peer_prices = []
    for p in products:
        for o in p.get('offers', []):
            peer_prices.append(o.get('priceCents', 0))
    scored = []
    for p in products:
        s, why = compute_score(p, attrs, peer_prices)
        scored.append((s, why, p))
    scored.sort(key=lambda x: x[0], reverse=True)
    ranked = [p for _,_,p in scored]
    reasons = {p['id']: why for (_, why, p) in scored}

    # Best Deal = absolute min price among eligible
    def min_price(prod: Dict[str, Any]) -> int:
        return min([o.get('priceCents', 10**9) for o in prod.get('offers', [])] or [10**9])

    best_deal = min(ranked, key=min_price) if ranked else None

    # Ensure diversity in alternatives
    top = ranked[:5]
    labels = {}
    if top:
        labels[top[0]['id']] = "Best Overall"
    if best_deal:
        labels[best_deal['id']] = "Best Deal"
    for p in top:
        labels.setdefault(p['id'], "Alternative")
    # Attach labels into product dicts (non-destructive copy)
    result = []
    for p in top:
        pd = dict(p)
        pd['label'] = labels.get(p['id'], "Alternative")
        result.append(pd)
    return result, reasons
