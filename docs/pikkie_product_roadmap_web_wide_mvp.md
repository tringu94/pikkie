# Pikkie — Product Roadmap (Web-wide MVP)

> Web‑first. MVP supports **any product category** and **large + niche reliable sources** from day one (breadth), with progressively deeper schemas for high‑traffic categories.

## Now (Weeks 1–6): Web‑wide MVP
- **Core loop**: Search → Clarify → Results (Top 5 + comparison + review summary + reasoning).
- **Coverage**: any category via **schema‑on‑read** (generic attribute extraction + best‑effort normalization).  
  - Prioritize stricter schemas for: TVs, Laptops, Clothing sizing, Small Appliances.  
  - All other categories: generic attribute cards (title, key specs extracted, price, condition, availability).
- **Sources**: large retailers (Amazon, Walmart, Best Buy, Target) **plus** niche/indie stores and refurb/open‑box outlets (BackMarket, Best Buy Open Box, brand outlets) where legally accessible; reliability allowlist and provenance tracked.
- **Review summaries**: at least two sources per product where available (retailer + editorial/community), balanced 2–3 sentences + pros/cons.
- **Preferences**: auto‑store per category; edits via prompt (no UI yet). Query‑time overrides.
- **Saved items** and **price‑drop email alert** (simple threshold).
- **Infra**: caching, observability, SEO basics, ToS/robots compliance.

## Next (Weeks 7–12): Depth + UX
- Expand source coverage (B&H, Micro Center, specialty apparel, furniture).  
- **Read‑only Preferences UI** (per‑category cards + global defaults).  
- Price history sparkline; more alert types (back‑in‑stock, %-drop tiers).  
- Retailer trust scores; region‑aware availability; diversity‑aware ranking.  
- Collections/boards; shareable permalinks.

## Later (post‑validation): Mobile Beta & Intelligence
- Mobile app (React Native/Flutter), push alerts.  
- Soft inference suggestions ("You often pick new‑only—save as default?").  
- Deeper category schemas (furniture dimensions, apparel fit graphs).  
- Merchant integrations and loyalty linking.

## Guardrails
- Respect robots.txt/ToS; prefer official feeds/APIs when possible.  
- Show price timestamp + source; disclose affiliate usage.  
- Source reliability allowlist and health checks; keep raw snapshots for disputes.

