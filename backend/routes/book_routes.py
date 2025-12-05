from flask import Blueprint, request
from services.book_service import BookService

book_bp = Blueprint("books", __name__)
book_service = BookService()

@book_bp.get("/")
def get_books():
    books = book_service.get_all_books()
    return {"books": books}

@book_bp.get("/search")
def search():
    keyword = request.args.get("query", "")

    results = book_service.search_books(keyword)

    return {"results": results}
 
@book_bp.put("/<int:book_id>")
def update_book(book_id):
    data = request.json

    updated = book_service.update_book(book_id, data)

    if not updated:
        return {"error": "Update failed"}, 400

    return {"message": "Book updated successfully"}

@book_bp.post("/add")
def add_book():
    data = request.json
    success = book_service.add_book(data)

    if not success:
        return {"error": "Failed to add book"}, 400

    return {"message": "Book added successfully"}


