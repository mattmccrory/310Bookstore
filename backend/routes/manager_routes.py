from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from utils.role_required import manager_required
from services.manager_service import ManagerService

manager_bp = Blueprint("manager", __name__)
service = ManagerService()

# View all orders
@manager_bp.get("/orders")
@jwt_required()
@manager_required
def all_orders():
    return {"orders": service.get_all_orders()}

# Update payment status
@manager_bp.post("/orders/update")
@jwt_required()
@manager_required
def update_order():
    data = request.json
    service.update_payment_status(data["order_id"], data["status"])
    return {"message": "Payment status updated"}

# Add new book
@manager_bp.post("/books/add")
@jwt_required()
@manager_required
def add_book():
    data = request.json
    service.add_book(
        data["title"],
        data["author"],
        data["buy_price"],
        data["rent_price"]
    )
    return {"message": "Book added"}

# Update book
@manager_bp.post("/books/update")
@jwt_required()
@manager_required
def update_book():
    data = request.json
    service.update_book(
        data["id"],
        data["title"],
        data["author"],
        data["buy_price"],
        data["rent_price"],
        data["available"]
    )
    return {"message": "Book updated"}
