from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()
ALERTS = []

class PriceDropSub(BaseModel):
    productId: str
    thresholdPercent: float = 5.0

@router.post("/alerts/price-drop")
def alert_price_drop(sub: PriceDropSub):
    ALERTS.append(sub.model_dump())
    return {"status": "subscribed", "total": len(ALERTS)}
