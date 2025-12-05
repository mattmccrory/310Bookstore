SHOW tables;

SELECT * FROM users;
SELECT * FROM orders;
SELECT * FROM order_items;
SELECT * FROM books;

SHOW PROCESSLIST;

ALTER TABLE order_items ADD COLUMN returned TINYINT DEFAULT 0;


ALTER TABLE books ADD COLUMN stock int;

ALTER TABLE books MODIFY COLUMN available int;


USE bookstore;

INSERT INTO books (title, author, buy_price, rent_price, available, stock) 
	VALUES
	("The Hobbit", "J.R.R. Tolkien", 18.00, 4.00, 10, 10),
	("1984", "George Orwell", 15.00, 3.00, 8, 8),
    ("Patriot Games", "Tom Clancy", 14.00, 3.00, 3, 3),
    ("The Gray Man","Mark Greaney", 16.00, 4.00, 4, 4),
    ("Jurassic Park","Michael Crichton", 20.00, 5.00, 2, 2),
    ("The Shadow of What was Lost","James Islington", 22.00, 5.00, 10, 10),
    ("The Way of Kings","Brandon Sanderson", 22.00, 5.00, 8, 8),
    ("Mistborn: The Final Empire","Brandon Sanderson", 20.00, 4.00, 7, 7);
    
INSERT INTO orders (user_id, payment_status, total_price)
	VALUES
    (1, "paid", 20.00),
    (1, "paid", 27.00);
    
INSERT INTO order_items (order_id, book_id, type, price, returned)
	VALUES
    (1, 2, "buy", 15.00, 1),
    (1, 7, "rent", 5.00, 0),
    (2, 6, "rent", 5.00, 0),
    (2, 4, "buy", 16.00, 1),
    (2, 1, "rent", 4.00, 1);