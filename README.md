# Pikkie MVP Starter

This repo is a **web-first, search-first** skeleton for Pikkie’s MVP. It includes:

- `.cursorrules` guardrails for Cursor
- `prompts/` for LLM templates
- `apps/web` (Next.js + TS + Tailwind) — minimal UI with Search and Results scaffolding
- `apps/api` (FastAPI) — `/search`, `/prefs/command`, `/products/{id}/reviews-summary`, `/save`, `/alerts/price-drop`
- `apps/api/fixtures/` — seed JSON for TVs, Laptops, Backpacks
- `packages/types` — shared TypeScript types
- `scripts/smoke.ts` — calls the API with sample queries

## Quick start

```bash
# Start infra
docker compose up -d

# API
cd apps/api
uvicorn main:app --reload

# Web
cd ../../apps/web
npm i
npm run dev
```

Then open http://localhost:3000 and try a query like: **"55-inch 4K TV under $600"**.

> NOTE: The API uses fixtures first. Replace provider stubs with real adapters incrementally.
