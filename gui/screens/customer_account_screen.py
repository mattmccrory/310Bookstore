import tkinter as tk
from tkinter import messagebox
from api import API
from utils.session import session

api = API()

class CustomerAccountScreen:
    def __init__(self, root):
        self.root = root

        self.frame = tk.Frame(root)
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="My Account", font=("Arial", 22)).pack(pady=15)

        # BACK BUTTON
        tk.Button(
            self.frame,
            text="Back",
            command=self.back_to_customer_home
        ).pack(pady=5)

        # Scrollable container
        self.container = tk.Frame(self.frame)
        self.container.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(self.container, highlightthickness=0)
        self.canvas.pack(side="left", fill="both", expand=True)

        self.scrollbar = tk.Scrollbar(self.container, orient="vertical", command=self.canvas.yview)
        self.scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.list_frame = tk.Frame(self.canvas)
        self.canvas.create_window((0, 0), window=self.list_frame, anchor="nw")

        self.list_frame.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfig(1, width=e.width))

        self.canvas.bind("<Enter>", lambda e: self.canvas.bind_all("<MouseWheel>", self.on_scroll))
        self.canvas.bind("<Leave>", lambda e: self.canvas.unbind_all("<MouseWheel>"))

        self.load_account_data()

    def on_scroll(self, event):
        delta = int(-1 * (event.delta / 120))
        self.canvas.yview_scroll(delta, "units")

    def load_account_data(self):
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        # Fetch order history + rented books
        orders, status1 = api.get_customer_orders(session.token)
        rentals, status2 = api.get_customer_rentals(session.token)

        # Purchase History Section
        tk.Label(self.list_frame, text="Purchase History", font=("Arial", 16)).pack(anchor="w", pady=10)

        if not orders:
            tk.Label(self.list_frame, text="No purchases found.").pack(anchor="w")
        else:
            for o in orders:
                tk.Label(
                    self.list_frame,
                    text=f"{o['title']} - ${o['price']}  (Bought on {o['date']})"
                ).pack(anchor="w")

        # Rented Books Section
        tk.Label(self.list_frame, text="\nRented Books", font=("Arial", 16)).pack(anchor="w", pady=10)

        if not rentals:
            tk.Label(self.list_frame, text="No active rentals.").pack(anchor="w")
        else:
            for r in rentals:
                frame = tk.Frame(self.list_frame)
                frame.pack(fill="x", pady=5)

                tk.Label(
                    frame,
                    text=f"{r['title']} (Rented on {r['rented_on']}, Due: {r['due_date']})",
                    font=("Arial", 8)
                ).pack(side="left")

                tk.Button(
                    frame,
                    text="Return",
                    command=lambda rid=r["rental_id"]: self.return_book(rid)
                ).pack(side="right")

        self.canvas.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

    def return_book(self, rental_id):
        res, status = api.return_rental(session.token, rental_id)

        if status != 200:
            messagebox.showerror("Error", res.get("error", "Failed to return book."))
        else:
            messagebox.showinfo("Success", "Book returned successfully!")
            self.load_account_data()

    def back_to_customer_home(self):
        self.frame.destroy()
        from screens.customer_home import CustomerHome
        CustomerHome(self.root)
