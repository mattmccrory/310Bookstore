from db.connection import get_db_connection

class OrderService:

    def create_order(self, user_id, items):

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # Calculate total price
        total_price = 0 

        for item in items:
            book_id = item["book_id"]
            action = item["type"]
            
            cursor.execute("SELECT buy_price, rent_price, stock, available FROM books WHERE id=%s",
                            (book_id,))
            book = cursor.fetchone()
            
            if not book:
                conn.close()
                return None, "Book not found"

            if action == "buy":
                if book["stock"] <= 0:
                    conn.close()
                    return None, f"Book #{book_id} out of stock"
                total_price += float(book["buy_price"])

            elif action == "rent":
                if book["available"] <= 0:
                    conn.close()
                    return None, f"Book #{book_id} unavailable for rent"
                total_price += float(book["rent_price"])

        # Insert into orders table
        cursor.execute("""
            INSERT INTO orders (user_id, payment_status, total_price)
            VALUES (%s, "Pending", %s)
        """, (user_id, total_price))

        order_id = cursor.lastrowid

        # Insert order_items
        for item in items:
            book_id = item["book_id"]
            action = item["type"]
            
            cursor.execute("""
                INSERT INTO order_items (order_id, book_id, type, price)
                SELECT %s, id, %s, 
                    CASE
                        WHEN %s = 'buy' THEN buy_price
                        ELSE rent_price
                    END
                FROM books WHERE id = %s
            """, (order_id, action, action, book_id))

            if action == "buy":
                cursor.execute("""
                    UPDATE books 
                    SET stock = stock - 1, available = available - 1
                    WHERE id=%s
                """, (book_id,))
            else:  # rent
                cursor.execute("""
                    UPDATE books 
                    SET available = available - 1
                    WHERE id=%s
                """, (book_id,))

        conn.commit()
        conn.close()

        return order_id, total_price
    
    def generate_bill(self, order_id):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # Get order info
        cursor.execute("""
            SELECT o.id, o.total_price, o.created_at, u.email
            FROM orders o
            JOIN users u ON o.user_id = u.id
            WHERE o.id = %s
        """, (order_id,))
        order = cursor.fetchone()

        # Get items
        cursor.execute("""
            SELECT oi.book_id, b.title, b.author, oi.type, oi.price
            FROM order_items oi
            JOIN books b ON oi.book_id = b.id
            WHERE oi.order_id = %s
        """, (order_id,))
        items = cursor.fetchall()

        conn.close()

        # Build email body text
        lines = [
            f"Order ID: {order['id']}",
            f"Date: {order['created_at']}",
            "",
            "Items:"
        ]

        for item in items:
            lines.append(
                f"- {item['title']} by {item['author']} "
                f"({item['type']}) - ${item['price']}"
            )

        lines.append("")
        lines.append(f"Total Amount: ${order['total_price']}")
        body = "\n".join(lines)

        return order["email"], body
    
    def save_receipt(self, order_id, body):
        filename = f"receipt_{order_id}.txt"
        with open(filename, "w") as f:
            f.write(body)
        return filename


    def get_all_orders(self):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT o.id AS order_id, 
                   o.user_id, 
                   u.username,
                   o.total_price,
                   o.payment_status,
                   o.created_at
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
            UPDATE orders
            SET payment_status = %s
            WHERE id = %s
        """, (status, order_id))

        conn.commit()
        conn.close()
        return True
