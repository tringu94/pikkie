def detect_category(text: str) -> str:
    t = (text or "").lower()
    if "tv" in t or "inch" in t and "4k" in t: return "tv"
    if "laptop" in t or "notebook" in t: return "laptop"
    if "backpack" in t or "daypack" in t: return "backpack"
    return "generic"
