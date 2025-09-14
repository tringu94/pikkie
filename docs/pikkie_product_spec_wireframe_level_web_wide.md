# Pikkie — Product Spec (Wireframe-level, Web-wide)

## 1) User Stories
- I can type a natural query for **any product category** (e.g., “durable hiking backpack under $120”).
- Pikkie asks clarifiers (brand likes/blocks, condition, channel, region, must‑haves) and remembers by category.
- I get **Top 5** results (Best Overall, Best Deal, 3 Alternatives) from **large + niche reliable sources**.
- I can scan a **comparison table** with normalized fields when known; otherwise a generic attribute table.
- I read a **review summary** synthesized from multiple sources with pros/cons.
- I understand **why** each pick appears (transparent reasoning).
- I can update preferences via prompt (until the future Preferences UI ships).
- I can save items and get price‑drop alerts.

## 2) End-to-End Flow
1) Search input → 2) Clarifiers modal → 3) Results page (Top 5 + table + review summary + reasoning) → 4) Save/Alert → 5) “Remember this preference?” chip.

## 3) Clarifiers (dynamic)
- Brand (liked/blocked).  
- Condition (new/refurb/open‑box/any).  
- Channel (online/in‑store).  
- Region/ZIP.  
- Category‑aware must‑haves (auto‑detected from query; e.g., capacity for backpacks, material for furniture).  

## 4) Results Composition
- **Top 5** cards: key spec bullets, price, condition, availability, source, badges (Best Overall/Deal/Alt).
- **Comparison**:
  - If category schema exists: canonical fields (e.g., TVs: size, resolution, panel).
  - Else: generic table: Key Attribute | Value (from extracted attributes).
- **Review Summary**: 2–3 sentences + 3 pros / 3 cons; sources listed.
- **Reasoning**: one‑liner per item referencing spec fit, price rank, reviews, availability, trust.

## 5) Review Intelligence
- Sources: retailer reviews, editorial sites, forums/community (when available).  
- Processing: dedupe, spam filtration, recency weighting, topic clustering.  
- Output: balanced narrative + pros/cons; keep provenance links.

## 6) Ranking & Deal Heuristic (generic)
```
score = w_spec*spec_fit + w_price*price_position + w_trust*retailer_trust
        + w_avail*availability + w_review*sentiment
Best Overall = argmax(score) under constraints.
Best Deal = min(price) among eligible (may include refurb/open‑box if allowed).
Alternatives = top‑N diverse by brand/specs/source.
```

## 7) Data Model (breadth‑first)
- **Schema‑on‑read**: attempt category mapping; fallback to generic attributes `{name: value}`.  
- **Provenance**: store source URL, timestamp, screenshot hash (if available).  
- Tables: users, preferences_global, preferences_category, preference_events, products, offers, reviews_raw, reviews_summary, search_sessions, rank_explanations, events.

## 8) APIs (draft)
- `POST /search` → `{ raw_query, geo, overrides? }` → `{ clarifiers?, results[], comparison[], reviews[], reasoning[] }`
- `POST /prefs/command` → natural‑language edits.  
- `GET /prefs/effective?category=…`  
- `GET /products/:id/reviews-summary`
- `POST /save`  
- `POST /alerts/price-drop`

## 9) Wireframes (ASCII)

**A) Home**
```
[ Pikkie ]  What are you shopping for today? [ durable hiking backpack under $120 ]
```

**B) Clarifiers**
```
Brand: [ Any v ]   Avoid: [           ]
Condition: (•) New  ( ) Refurb  ( ) Open-box  ( ) Any
Channel: [x] Online  [x] In-store   ZIP: [ 94105 ]
Must-haves (detected): Capacity [20–30L]  Material [Any v]
[Remember for Backpacks]   [Search]
```

**C) Results**
```
Best Overall                          Best Deal
+----------------------+              +----------------------+
| BrandX Trek 28L      |              | IndieGear 24L        |
| $98  New  2-day ship |              | $69  Open-box        |
| Why: spec fit + trust|              | Why: lowest price    |
+----------------------+              +----------------------+

Alternatives: [ BrandY 30L $89 ] [ BrandZ 25L $75 ] [ MakerM 26L $95 ]

Comparison Table (generic if no schema)
Attribute          | BrandX Trek 28L | IndieGear 24L | BrandY 30L | ...
Capacity (L)       | 28              | 24            | 30         |
Material           | Nylon 420D      | Recycled Poly | Nylon 600D |
Weight             | 0.9kg           | 0.8kg         | 1.0kg      |

Review Summary (BrandX Trek 28L)
"Most users praise comfort and pocket layout; some mention strap fray over time."
Pros: Comfortable; Good organization; Light
Cons: Strap wear; Zipper stiffness; Few color options
```

## 10) NFRs
- P95 response (cached) ≤ 2.5s; uncached ≤ 6s.  
- Graceful degradation if some sources fail.  
- Robots/ToS respected; affiliate disclosure; source timestamps.  
- Accessibility: keyboard/table nav; alt text.  
- Privacy: export/delete preferences; explicit consent for memory.

