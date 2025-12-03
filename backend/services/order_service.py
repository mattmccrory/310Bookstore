from db.connection import get_db_connection

class OrderService:

    def create_order(self, user_id, items):
        """
        items = [
            {"book_id": 3, "type": "buy"},
            {"book_id": 8, "type": "rent"}
        ]
        """

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        # Calculate total price
        total_price = 0

        for item in items:
            cursor.execute(
                "SELECT buy_price, rent_price FROM books WHERE id = %s",
                (item["book_id"],)
            )
            book = cursor.fetchone()

            if item["type"] == "buy":
                total_price += float(book["buy_price"])
            else:
                total_price += float(book["rent_price"])

        # Insert into orders table
        cursor.execute("""
            INSERT INTO orders (user_id, total_price)
            VALUES (%s, %s)
        """, (user_id, total_price))

        order_id = cursor.lastrowid

        # Insert order_items
        for item in items:
            cursor.execute("""
                INSERT INTO order_items (order_id, book_id, type, price)
                VALUES (%s, %s, %s, (
                    SELECT CASE
                        WHEN %s = 'buy' THEN buy_price
                        ELSE rent_price
                    END
                    FROM books WHERE id = %s
                ))
            """, (
                order_id,
                item["book_id"], 
                item["type"],
                item["type"],
                item["book_id"]
            ))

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
