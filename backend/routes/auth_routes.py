from flask import Blueprint

auth_bp = Blueprint("auth", __name__)

@auth_bp.get("/test")
def test():
    return {"msg": "auth routes working"}