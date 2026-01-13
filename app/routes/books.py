from fastapi import APIRouter, Query
from app.services.book_services import get_popular_books, recommend_books

router = APIRouter(
    prefix="/books",
    tags=["Books"]
)

@router.get("/popular")
def popular_books():
    return get_popular_books()


@router.get("/recommend")
def recommend(book_name: str = Query(..., description="Exact book title")):
    return recommend_books(book_name)
