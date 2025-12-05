from flask import Blueprint, request
from services.order_service import OrderService
from flask_jwt_extended import jwt_required, get_jwt_identity

order_bp = Blueprint("orders", __name__)
order_service = OrderService()

@order_bp.post("/create")
@jwt_required()
def create_order():
    user_id = int(get_jwt_identity())
    data = request.json
    items = data.get("items", [])

    order_id, total_price = order_service.create_order(user_id, items)

    if not order_id:
        return {"error": total_price}, 400

    email, bill_text = order_service.generate_bill(order_id)

    filename = order_service.save_receipt(order_id, bill_text)

    return {
        "message": "Order created successfully",
        "order_id": order_id,
        "total_price": total_price,
        "receipt" : filename
    }
    
@order_bp.get("/all")
def get_all_orders():
    orders = order_service.get_all_orders()
    return {"orders": orders}

@order_bp.put("/payment/<int:order_id>")
def update_payment(order_id):
    new_status = request.json.get("payment_status")
    order_service.update_payment_status(order_id, new_status)
    return {"message": "Payment updated."}

