import tkinter as tk
from tkinter import messagebox
from api import API
from utils.session import session

api = API()

class CustomerHome:
    def __init__(self, root):
        self.root = root
        self.frame = tk.Frame(root)
        self.frame.pack(fill="both", expand=True)

        top_buttons = tk.Frame(self.frame)
        top_buttons.pack(pady=10)

        tk.Button(top_buttons, text="View Cart", command=self.open_cart).pack(side="left", padx=5)
        tk.Button(top_buttons, text="Account", command=self.open_account).pack(side="left", padx=5)
        tk.Button(top_buttons, text="Logout", command=self.logout).pack(side="left", padx=5)

        tk.Label(self.frame, text="Available Books", font=("Arial", 18)).pack(pady=10)

        # Search box
        search_frame = tk.Frame(self.frame)
        search_frame.pack(pady=5)

        self.search_entry = tk.Entry(search_frame, width=30)
        self.search_entry.pack(side="left")

        tk.Button(
            search_frame,
            text="Search",
            command=self.search_books
        ).pack(side="left", padx=5)

        # Scrollable list container
        self.list_container = tk.Frame(self.frame)
        self.list_container.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(self.list_container)
        self.canvas.pack(side="left", fill="both", expand=True)

        self.scrollbar = tk.Scrollbar(self.list_container, orient="vertical", command=self.canvas.yview)
        self.scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        self.list_frame = tk.Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.list_frame, anchor="nw")

        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        self.display_books()

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
    
    def display_books(self):
        # clear the inner list_frame children
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        data, status = api.search_books(session.token, " ")

        if status != 200:
            messagebox.showerror("Error", "Failed to load books.")
            return

        books = data.get("results", [])

        for book in books:
            self._render_book(book)

    
    def open_cart(self):
        # destroy this whole screen and open cart
        self.frame.destroy()
        from screens.cart_screen import CartScreen
        CartScreen(self.root)

    def search_books(self):
        query = self.search_entry.get().strip()

        if not query:
            self.display_books()
            return

        data, status = api.search_books(session.token, query)

        # Clear previous list
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        results = data.get("results", []) if isinstance(data, dict) else data

        if not results:
            tk.Label(self.list_frame, text="No results found.", font=("Arial", 12)).pack()
            # update scrollregion
            return

        for book in results:
            self._render_book(book)

    def _render_book(self, book):
        frame = tk.Frame(self.list_frame, bd=1, relief="solid", padx=10, pady=10)
        frame.pack(fill="x", pady=5)

        tk.Label(frame, text=f"{book['title']} by {book['author']}", font=("Arial", 14)).pack(anchor="w")
        tk.Label(frame, text=f"Buy: ${book['buy_price']}  |  Rent: ${book['rent_price']}").pack(anchor="w")

        tk.Label(
            frame,
            text=f"Stock: {book['stock']} | Available: {book['available']}",
            font=("Arial", 11)
        ).pack(anchor="w", pady=2)

        btn_frame = tk.Frame(frame)
        btn_frame.pack(anchor="e")
        
        can_buy = int(book["available"]) > 0
        can_rent = int(book["available"]) > 0

        buy_btn = tk.Button(
            btn_frame,
            text="Buy",
            command=lambda: self.add_to_cart(book, "buy"),
            state=("normal" if can_buy else "disabled"),
            disabledforeground="gray"
        )
        buy_btn.pack(side="left", padx=5)

        rent_btn = tk.Button(
            btn_frame,
            text="Rent",
            command=lambda: self.add_to_cart(book, "rent"),
            state=("normal" if can_rent else "disabled"),
            disabledforeground="gray"
        )
        rent_btn.pack(side="left")

    def add_to_cart(self, book, action_type):
        
        if action_type == "buy" and int(book["available"]) <= 0:
            messagebox.showerror("Unavailable", f"{book['title']} is not available for purchase.")
            return

        if action_type == "rent" and int(book["available"]) <= 0:
            messagebox.showerror("Unavailable", f"{book['title']} is not available for rent.")
            return
        
        price = book["buy_price"] if action_type == "buy" else book["rent_price"]

        try:
            price_val = float(price)
        except Exception:
            price_val = 0.0

        session.cart.append({
            "book_id": book["id"],
            "title": book["title"],
            "type": action_type,
            "price": price_val
        })

        messagebox.showinfo("Added", f"{book['title']} added to cart as {action_type}.")

    def logout(self):
        from screens.login_screen import LoginScreen
        from screens.home_screen import HomeScreen
        session.clear()
        self.frame.destroy()
        LoginScreen(self.root, lambda: HomeScreen(self.root))

    def open_account(self):
        self.frame.destroy()
        from screens.customer_account_screen import CustomerAccountScreen
        CustomerAccountScreen(self.root)
