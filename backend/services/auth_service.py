from db.connection import get_db_connection
from flask_bcrypt import Bcrypt
from flask_jwt_extended import create_access_token

bcrypt = Bcrypt()

class AuthService:

    def register(self, username, email, password):
        hashed = bcrypt.generate_password_hash(password).decode("utf-8")

        conn = get_db_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO users (username, email, password_hash, role)
            VALUES (%s, %s, %s, %s)
        """, (username, email, hashed, "customer"))

        conn.commit()
        conn.close()

    def login(self, username, password):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM users WHERE username = %s", (username,))
        user = cursor.fetchone()
        conn.close()

        if not user:
            return None

        if not bcrypt.check_password_hash(user["password_hash"], password):
            return None

        # Create JWT token
        token = create_access_token(identity={
            "id": user["id"],
            "username": user["username"],
            "role": user["role"]
        })

        return token
