from flask import Blueprint, request
from services.auth_service import AuthService
from flask_jwt_extended import jwt_required, get_jwt_identity

auth_bp = Blueprint("auth", __name__)
auth_service = AuthService()

@auth_bp.get("/me")
@jwt_required()
def me():
    user = int(get_jwt_identity())
    return {"user": user}

@auth_bp.post("/register")
def register():
    data = request.json
    auth_service.register(
        data["username"],
        data["email"],
        data["password"]
    )
    return {"message": "Registration successful"}

@auth_bp.post("/login")
def login():
    data = request.json
    user, token = auth_service.login(
        data["username"],
        data["password"]
    )

    if not token:
        return {"error": "Invalid username or password"}, 401

    return {
        "message": "Login successful",
        "token": token,
        "user": {
            "id": user["id"],
            "username": user["username"],
            "role": user["role"]
        }
    }

