from db.connection import get_db_connection

class BookService:

    def search_books(self, keyword):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        query = """
        SELECT id, title, author, buy_price, rent_price, available, stock
        FROM books
        WHERE title LIKE %s OR author LIKE %s
        """

        like = f"%{keyword}%"
        cursor.execute(query, (like, like))

        books = cursor.fetchall()
        conn.close()

        return books

    def get_all_books(self):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, title, author, buy_price, rent_price, available, stock
            FROM books
        """)

        books = cursor.fetchall()
        conn.close()
        return books
    
    def update_book(self, book_id, data):
        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
            UPDATE books
            SET title=%s, author=%s, buy_price=%s, rent_price=%s, stock=%s, available=%s
            WHERE id=%s
        """

        cursor.execute(query, (
            data["title"],
            data["author"],
            data["buy_price"],
            data["rent_price"],
            data["stock"],
            data["available"],
            book_id
        ))

        conn.commit()
        success = cursor.rowcount > 0
        conn.close()

        return success
    
    def add_book(self, data):
        conn = get_db_connection()
        cursor = conn.cursor()

        query = """
            INSERT INTO books (title, author, buy_price, rent_price, stock, available)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.execute(query, (
            data["title"],
            data["author"],
            data["buy_price"],
            data["rent_price"],
            data["stock"],
            data["stock"]  # available = stock initially
        ))

        conn.commit()
        success = cursor.rowcount > 0
        conn.close()

        return success
