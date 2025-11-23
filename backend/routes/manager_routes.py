from flask import Blueprint

manager_bp = Blueprint("manager", __name__)

@manager_bp.get("/test")
def test():
    return {"msg": "manager routes working"}