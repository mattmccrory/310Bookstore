from flask import Blueprint

book_bp = Blueprint("books", __name__)

@book_bp.get("/test")
def test():
    return {"msg": "book routes working"}