from flask import Blueprint

order_bp = Blueprint("orders", __name__)

@order_bp.get("/test")
def test():
    return {"msg": "order routes working"}