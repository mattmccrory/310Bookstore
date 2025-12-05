import tkinter as tk
from tkinter import messagebox
from utils.session import session
from api import API

api = API()

class CartScreen:
    def __init__(self, root):
        self.root = root

        self.frame = tk.Frame(root)
        self.frame.pack(fill="both", expand=True, pady=20)

        tk.Label(self.frame, text="Your Cart", font=("Arial", 18)).pack()

        self.total_label = tk.Label(self.frame, text="", font=("Arial", 14))
        self.total_label.pack(pady=5)

        self.items_frame = tk.Frame(self.frame)
        self.items_frame.pack(fill="both", expand=True)

        self.render_items()

        btn_frame = tk.Frame(self.frame)
        btn_frame.pack(pady=10)

        tk.Button(
            btn_frame,
            text="Place Order",
            command=self.place_order
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="Clear Cart",
            command=self.clear_cart
        ).pack(side="left", padx=5)

        tk.Button(
            btn_frame,
            text="Back",
            command=self.go_back
        ).pack(side="left", padx=5)

    def render_items(self):
        for widget in self.items_frame.winfo_children():
            widget.destroy()

        if not session.cart:
            tk.Label(self.items_frame, text="Cart is empty.").pack()
            self.total_label.config(text="Total: $0.00")
            return

        total = 0

        for idx, item in enumerate(session.cart):
            total += item["price"]

            row = tk.Frame(self.items_frame)
            row.pack(fill="x", pady=5)

            tk.Label(
                row,
                text=f"{item['title']}  |  {item['type'].capitalize()}  |  ${item['price']}",
                font=("Arial", 12)
            ).pack(side="left")

            tk.Button(
                row,
                text="Remove",
                command=lambda i=idx: self.remove_item(i)
            ).pack(side="right")

        self.total_label.config(text=f"Total: ${total:.2f}")

    def remove_item(self, index):
        session.cart.pop(index)
        self.render_items()

    def clear_cart(self):
        session.cart = []
        self.render_items()

    def place_order(self):
        if not session.cart:
            messagebox.showerror("Error", "Your cart is empty.")
            return

        # Convert cart to backend expected format
        items = [
            {"book_id": item["book_id"], "type": item["type"]}
            for item in session.cart
        ]

        data, status = api.create_order(session.token, items)

        if status != 200:
            print("ORDER ERROR:", data, status)
            messagebox.showerror("Error", data.get("error", "Order failed"))
            return

        messagebox.showinfo(
            "Success",
            f"Order placed!\nOrder ID: {data['order_id']}\nBill emailed to you."
        )

        session.cart = []
        self.go_back()

    def go_back(self):
        self.frame.destroy()
        from screens.customer_home import CustomerHome
        CustomerHome(self.root)
