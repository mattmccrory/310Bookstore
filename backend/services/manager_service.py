from db.connection import get_db_connection

class ManagerService:

    def get_all_orders(self):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT o.id, o.user_id, o.total_price, o.payment_status, o.created_at,
                   u.username
            FROM orders o
            JOIN users u ON o.user_id = u.id
            ORDER BY o.created_at DESC
        """)

        orders = cursor.fetchall()
        conn.close()
        return orders

    def update_payment_status(self, order_id, status):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE orders SET payment_status = %s WHERE id = %s
        """, (status, order_id))
        conn.commit()
        conn.close()

    def add_book(self, title, author, buy_price, rent_price):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO books (title, author, buy_price, rent_price, available)
            VALUES (%s, %s, %s, %s, TRUE)
        """, (title, author, buy_price, rent_price))
        conn.commit()
        conn.close()

    def update_book(self, book_id, title, author, buy_price, rent_price, available):
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE books
            SET title = %s, author = %s, buy_price = %s, rent_price = %s, available = %s
            WHERE id = %s
        """, (title, author, buy_price, rent_price, available, book_id))
        conn.commit()
        conn.close()
