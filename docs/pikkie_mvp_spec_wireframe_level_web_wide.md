# Pikkie — MVP Spec (Wireframe-level, Web-wide)

> MVP supports **any product category** and searches **large brands + niche reliable sources**. Breadth via schema‑on‑read; depth for a few high‑traffic categories.

## 1) In‑Scope (P0)
- **Core loop**: Search → Clarify → Results (Top 5 + comparison + review summary + reasoning).
- **Coverage**: all categories through generic attribute extraction + normalization where possible.  
  - Deepened schemas: TVs, Laptops, Clothing sizing, Small Appliances.  
  - Others: generic comparison with extracted attributes.
- **Sources**: large retailers (Amazon, Walmart, Best Buy, Target) **and** niche/indie stores + refurb/open‑box outlets (e.g., BackMarket, Best Buy Open Box) where allowed.  
  - Reliability allowlist; provenance stored (URL, timestamp).
- **Review summaries**: at least 2 sources per product when available; balanced 2–3 sentences + pros/cons.
- **Preferences**: auto‑store per category; prompt‑based edits; query‑time overrides.
- **Saved items** + **price‑drop email alert** (simple threshold, e.g., ≥5% drop).

## 2) Out‑of‑Scope (P0)
- Full Preferences UI (read/edit screens).  
- Advanced coupon stacking; complex loyalty integrations.  
- Mobile app (post web validation).

## 3) Acceptance Criteria
- Clarifiers persist by category and are auto‑applied next searches.  
- Top 5 always includes **Best Overall** and **Best Deal** when available.  
- For categories without a strict schema, render a **generic attribute table**.  
- Review summary present for ≥80% of products with at least two sources.  
- Reasoning strings cite ≥3 signals (spec/attributes, price/availability, review sentiment, retailer trust).  
- P95 (cached) ≤ 2.5s; uncached ≤ 6s.  
- Price‑drop alert triggers when observed price decreases by ≥5% from last seen.

## 4) UX Wireframes (ASCII)
**Search → Clarify → Results** (generic)
```
[ Search bar ]  →  Clarifiers modal (brand, condition, channel, ZIP, detected must‑haves)
               →  Results: Top 5 cards + Comparison (schema or generic) + Review Summary + Reasoning
               →  [Save] [Price‑drop Alert]  +  "Remember this preference?" chip
```

## 5) Ranking & Deal Logic (generic)
```
score = w_attr*attribute_fit + w_price*price_position + w_trust*retailer_trust
        + w_avail*availability + w_review*sentiment
Best Overall = highest score under constraints; Best Deal = lowest eligible price.
```

## 6) Data & APIs
- Schema‑on‑read with category detection; fallback to generic attributes.  
- Provenance for each offer (source, timestamp); show price freshness.  
- APIs: `/search`, `/prefs/command`, `/prefs/effective`, `/products/:id/reviews-summary`, `/save`, `/alerts/price-drop`.

## 7) Observability & QA
- Instrument funnel (search → clarifiers → results → click/save).  
- Track override rate (signals preference friction).  
- Unit tests for attribute mappers; snapshot tests for reasoning strings; E2E for the core loop.  
- Legal review for sources; robots/ToS compliance.

