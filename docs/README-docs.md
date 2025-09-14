# Pikkie Docs — README

This folder contains the product docs that guide the Pikkie MVP build in Cursor. It’s optimized for a **web-first, search-first, web-wide** MVP and for vibe-coding with Cursor.

## Index
- [Product Vision](./Product%20Vision.md) — Why we exist, audience, value prop, principles, success metrics.
- [Product Roadmap](./Product%20Roadmap.md) — Now/Next/Later plan for web-wide MVP, depth, and mobile.
- [Product Spec (Wireframe)](./Product%20Spec%20(Wireframe).md) — User stories, flows, results composition, review intelligence, ranking heuristic, APIs, wireframes.
- [MVP Spec (Wireframe)](./MVP%20Spec%20(Wireframe).md) — In-scope, out-of-scope, acceptance criteria, UX wireframes, QA.
- [MVP Definition](./MVP%20Definition.md) — One-sentence definition, capabilities, quality bars, success measures.

## How to use these in Cursor
1. **Pin the docs**: Open a relevant file and click the pin/attach button in the chat so Cursor uses it as context when generating code.
2. **Reference sections explicitly** in prompts:  
   _“Implement the Results UI per **MVP Spec (Wireframe)** acceptance criteria.”_
3. **Keep Cursor on rails with `.cursorrules`**: Ensure the repo root has a short `.cursorrules` that mirrors the key constraints (Top 5, clarify-first, web-wide, review summary, reasoning, prefs behavior).
4. **Turn specs into tasks**: Create `/docs/TASKS.md` with checkboxes derived from the acceptance criteria; ask Cursor to “Implement TASK-# per the pinned spec.”

## Suggested dev workflow
1. **Scaffold** (done in the starter): `apps/web` (Next.js), `apps/api` (FastAPI), `packages/types`, `prompts/`.
2. **Build the core loop**: Search → Clarify → Results (Top 5 + comparison + review summary + reasoning).
3. **Start with fixtures**, then plug in provider adapters (large + niche reliable sources).
4. **Normalization**: schema-on-read for any category; deeper mappers for TVs/Laptops/Clothing/Small Appliances.
5. **Review summaries**: use `prompts/review_summary.md`; cache results.
6. **Telemetry & QA**: instrument funnel; add snapshot tests for “why this pick”.

## Contributing to docs
- Keep docs **short, precise, actionable**. Update acceptance criteria whenever behavior changes.
- Use **semantic sections** (e.g., “Acceptance Criteria”, “API Contract”) so Cursor can target them in prompts.
- Record decisions in a `Changelog` section at the bottom of each file if behavior changes mid-build.

## House rules (from `.cursorrules`)
- Clarify-first flow. Results show **Top 5** (Best Overall, Best Deal, 3 Alternatives).
- Support **any category** via schema-on-read; show generic comparison when no strict schema exists.
- Search **large brands + niche reliable sources**; include **provenance & price timestamps**.
- **Review summaries**: 2–3 balanced sentences + exactly 3 pros & 3 cons (multi-source when available).
- **Preferences**: auto-store per category; edits via prompt; query-time overrides (no UI in MVP).
- P95 (cached) ≤ 2.5s; uncached ≤ 6s; accessible; graceful degradation.

## Quick prompts you can paste into Cursor
- “Implement `/search` end-to-end using the pinned **Product Spec (Wireframe)**: parse → prefs merge → provider adapters (fixtures for now) → normalization/dedupe → ranking/top 5 → review summaries → JSON response per **packages/types**.”
- “Create `ClarifiersModal` per the pinned spec: brand likes/blocks, condition, channel, ZIP, detected must-haves. Persist per category; show ‘Remember for <category>?’ chip.”
- “Implement ranking heuristic and labels (Best Overall / Best Deal / Alternatives) per the spec. Include a ‘why’ string with ≥3 signals.”

---

_This README is meant to live at `/docs/README.md`. If it’s elsewhere, update the relative links above._
