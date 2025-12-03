from flask import Blueprint, request
from services.order_service import OrderService
from flask_jwt_extended import jwt_required, get_jwt_identity
from services.email_service import EmailService

order_bp = Blueprint("orders", __name__)
order_service = OrderService()
email_service = EmailService()

@order_bp.post("/create")
@jwt_required()
def create_order():
    data = request.json
    items = data.get("items", [])

    user = get_jwt_identity()
    user_id = user["id"]

    order_id, total_price = order_service.create_order(user_id, items)

    email, bill_text = order_service.generate_bill(order_id)

    email_service.send_email(
        to_email=email,
        subject=f"Your Order #{order_id}",
        body=bill_text
    )

    return {
        "message": "Order created successfully",
        "order_id": order_id,
        "total_price": total_price
    }
