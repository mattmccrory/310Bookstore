from flask import Blueprint
from flask_jwt_extended import jwt_required, get_jwt_identity
from services.order_history_service import OrderHistoryService

history_bp = Blueprint("history_bp", __name__)
history_service = OrderHistoryService()

@history_bp.get("/orders/mine")
@jwt_required()
def get_my_orders():
    user_id = int(get_jwt_identity())
    return history_service.get_purchases(user_id), 200


@history_bp.get("/rentals/mine")
@jwt_required()
def get_my_rentals():
    user_id = int(get_jwt_identity())
    return history_service.get_rentals(user_id), 200

 
@history_bp.put("/rentals/return/<int:rental_id>")
@jwt_required()
def return_book(rental_id):
    user_id = int(get_jwt_identity())

    ok = history_service.return_rental(rental_id, user_id)

    if not ok:
        return {"error": "Rental not found or already returned"}, 400

    return {"message": "Book returned successfully"}, 200
