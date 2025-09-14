from fastapi import APIRouter
from pydantic import BaseModel
from typing import Any, Dict, List
from ...providers.fixture import FixtureProvider
from ...utils.category_detect import detect_category
from ...utils.normalization import normalize_products
from ...utils.dedupe import dedupe
from ...ranking.compose import compose_top5
from ...reviews.summarize import summarize_reviews_stub

router = APIRouter()
provider = FixtureProvider()

class SearchRequest(BaseModel):
    raw_query: str
    geo: Dict[str, Any] | None = None
    overrides: Dict[str, Any] | None = None

@router.post("/search")
def search(req: SearchRequest):
    # naive parsing for skeleton
    category = detect_category(req.raw_query)
    normalized_query = {
        "category": category,
        "attributes": {},
        "constraints": {},
        "channels": {"online": True, "in_store": True},
        "geo": req.geo or {},
        "preference_overrides": req.overrides or {}
    }
    raw = provider.search(normalized_query)
    products = dedupe(normalize_products(raw))
    top5, reasons = compose_top5(products, normalized_query["attributes"])

    # Comparison: generic attribute table (skeleton)
    comparison = {"type": "generic", "attributes": {}}
    if top5:
        keys = set()
        for p in top5:
            for k in (p.get("specs") or {}).keys():
                keys.add(k)
        for k in sorted(keys):
            comparison["attributes"][k] = {p["id"]: p.get("specs", {}).get(k) for p in top5}

    reviewSummaries = {p["id"]: summarize_reviews_stub(p["id"]) for p in top5}
    reasoning = {p["id"]: reasons.get(p["id"], "") for p in top5}

    return {
        "clarifiers": {"asked": ["brand", "condition", "channel", "zip"]},
        "top5": top5,
        "comparison": comparison,
        "reviewSummaries": reviewSummaries,
        "reasoning": reasoning
    }
