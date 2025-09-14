from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict, Any

router = APIRouter()
SAVED: Dict[str, Any] = {}

class SaveItem(BaseModel):
    productId: str
    offerUrl: str

@router.post("/save")
def save_item(item: SaveItem):
    SAVED[item.productId] = {"offerUrl": item.offerUrl}
    return {"status": "saved", "count": len(SAVED)}
