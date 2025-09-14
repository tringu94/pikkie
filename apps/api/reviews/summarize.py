from typing import Dict
# Placeholder: in your environment, call an LLM using prompts/review_summary.md
def summarize_reviews_stub(product_id: str) -> Dict:
    return {
        "productId": product_id,
        "summary": "Most users praise overall value; some note minor issues depending on use.",
        "pros": ["Good value", "Meets expectations", "Easy setup"],
        "cons": ["Limited accessories", "Potential QC variance", "Average support"],
        "sources": [{"name": "Retailer A", "url": "https://example.com"}],
        "updatedAt": "2025-09-13T00:00:00Z"
    }
