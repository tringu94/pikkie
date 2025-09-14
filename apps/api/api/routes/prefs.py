from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any

router = APIRouter()

class PrefsCommand(BaseModel):
    text: str
    category: str | None = None

@router.post("/prefs/command")
def prefs_command(cmd: PrefsCommand):
    # Skeleton: just echo back
    return {"status": "ok", "applied": {"category": cmd.category or "auto", "changes": cmd.text}}
