from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from utils.error_handlers import register_error_handlers


app = Flask(__name__)
CORS(app)
app.config['JWT_SECRET_KEY'] = 'supersecretkey123'  # move to .env later
jwt = JWTManager(app)
register_error_handlers(app)

from routes.auth_routes import auth_bp
from routes.book_routes import book_bp
from routes.order_routes import order_bp
from routes.manager_routes import manager_bp
from routes.order_history_routes import history_bp

app.register_blueprint(history_bp)
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(book_bp, url_prefix="/books")
app.register_blueprint(order_bp, url_prefix="/orders")
app.register_blueprint(manager_bp, url_prefix="/manager")

@app.get("/")
def home():
    return {"message": "Backend running"}

if __name__ == "__main__":
    app.run(debug=True)