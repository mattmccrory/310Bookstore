from flask import Blueprint, request
from services.book_service import BookService

book_bp = Blueprint("books", __name__)
book_service = BookService()

@book_bp.get("/search")
def search():
    keyword = request.args.get("keyword", "")

    results = book_service.search_books(keyword)

    return {"results": results}
