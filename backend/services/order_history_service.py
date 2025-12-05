from db.connection import get_db_connection

class OrderHistoryService:

    def get_purchases(self, user_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT 
                oi.id AS item_id,
                b.title,
                oi.price,
                o.created_at AS date
            FROM order_items oi
            JOIN orders o ON o.id = oi.order_id
            JOIN books b ON b.id = oi.book_id
            WHERE o.user_id = %s 
            ORDER BY o.created_at DESC
        """, (user_id,))

        results = cursor.fetchall()
        conn.close()
        return results

    def get_rentals(self, user_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT 
                oi.id AS rental_id,
                b.title,
                o.created_at AS rented_on,
                DATE_ADD(o.created_at, INTERVAL 14 DAY) AS due_date
            FROM order_items oi
            JOIN orders o ON o.id = oi.order_id
            JOIN books b ON b.id = oi.book_id
            WHERE o.user_id = %s 
              AND oi.type = 'rent'
              AND oi.returned = 0
        """, (user_id,))

        rentals = cursor.fetchall()
        conn.close()
        return rentals

    def return_rental(self, rental_id, user_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # Ensure the rental belongs to the right user and is active
        cursor.execute("""
            SELECT oi.book_id
            FROM order_items oi
            JOIN orders o ON o.id = oi.order_id
            WHERE oi.id = %s
              AND o.user_id = %s
              AND oi.type = 'rent'
              AND oi.returned = 0
        """, (rental_id, user_id))

        rental = cursor.fetchone()
        if not rental:
            conn.close()
            return None

        # Mark returned
        cursor.execute("UPDATE order_items SET returned = 1 WHERE id = %s", (rental_id,))

        # Increase available
        cursor.execute("UPDATE books SET available = available + 1 WHERE id = %s",
                       (rental["book_id"],))

        conn.commit()
        conn.close()
        return True 
