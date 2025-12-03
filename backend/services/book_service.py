from db.connection import get_db_connection

class BookService:

    def search_books(self, keyword):
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)

        query = """
        SELECT id, title, author, buy_price, rent_price
        FROM books
        WHERE title LIKE %s OR author LIKE %s
        """

        like = f"%{keyword}%"
        cursor.execute(query, (like, like))

        books = cursor.fetchall()
        conn.close()

        return books
