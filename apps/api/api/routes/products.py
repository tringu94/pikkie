from fastapi import APIRouter
from ...reviews.summarize import summarize_reviews_stub

router = APIRouter()

@router.get("/products/{pid}/reviews-summary")
def reviews_summary(pid: str):
    return summarize_reviews_stub(pid)
