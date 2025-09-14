# Pikkie — MVP Definition (What the MVP Does)

## One‑sentence Definition
Pikkie’s MVP is a **web‑first, search‑first** AI shopping assistant that can query **any product category** across **large brands and niche reliable sources** on the web, normalize results, and present **Top 5** picks with comparison, multi‑site review summaries, and transparent reasoning—while remembering user preferences by category.

## Capabilities
1) **Clarify‑then‑search**: Collect brand likes/blocks, condition (new/refurb/open‑box), channel (online/in‑store), and region/ZIP before searching.  
2) **Web‑wide coverage**: Aggregate offers from enterprise retailers, indie/niche stores, marketplaces, and refurb/open‑box outlets—subject to robots/ToS.  
3) **Normalization**: Deduplicate products (SKU/GTIN/MPN), extract key attributes, and align into comparable records; fall back to generic attributes when needed.  
4) **Top 5 results**: Best Overall (value/quality/fit), Best Deal (lowest eligible price), and three diverse Alternatives.  
5) **Comparison table**: Canonical fields for supported categories; generic attribute table for others.  
6) **Review intelligence**: Multi‑source summaries (2–3 sentences) + pros/cons, with provenance.  
7) **Explainability**: Clear reasoning on why each pick is shown (spec/attributes fit, price/availability, retailer trust, sentiment).  
8) **Memory**: Auto‑store clarifier answers per category; user can change via prompt (future UI will expose and edit preferences).  
9) **Saves & alerts**: Save items and receive price‑drop email alerts (simple threshold).

## Out of Scope (MVP)
- Preferences UI (read/edit).  
- Complex coupon stacking/loyalty.    
- Guaranteed coverage of every obscure site (best‑effort under reliability/ToS constraints).

## Quality Bars
- Review summary present for ≥80% of products with ≥2 sources.  
- P95 response (cached) ≤ 2.5s; uncached ≤ 6s.  
- Transparent price timestamp and source for each offer.  
- Robots/ToS respected; affiliate disclosure.

## Success Measures (to proceed to mobile)
- ≥35–40% session click‑through/save; ≥25% 7‑day repeat; ≥60% preference acceptance; <4 min time‑to‑decision.

