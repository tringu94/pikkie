Extract a normalized query object from user text.

Return JSON ONLY with keys:
- category: string (best-guess product category, lowercase singular: "tv", "laptop", "backpack"; if unknown, "generic")
- attributes: object (key details like size, color, material, capacity, resolution)
- constraints: { price_max?: number, condition?: "new"|"refurb"|"open_box"|"any" }
- channels: { online: boolean, in_store: boolean }
- geo: { postal_code?: string }
- preference_overrides: object (temporary, per-search overrides)

Text: "{USER_TEXT}"
