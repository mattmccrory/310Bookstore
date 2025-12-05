import tkinter as tk
from tkinter import messagebox
from api import API
from utils.session import session

api = API()

class OrdersScreen:
    def __init__(self, root):
        self.root = root

        self.frame = tk.Frame(root)
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="All Orders", font=("Arial", 22)).pack(pady=15)

        tk.Button(self.frame, text="Back", command=self.back).pack()

        self.container = tk.Frame(self.frame)
        self.container.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(self.container)
        self.canvas.pack(side="left", fill="both", expand=True)

        self.scrollbar = tk.Scrollbar(self.container, orient="vertical", command=self.canvas.yview)
        self.scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.inner = tk.Frame(self.canvas)
        self.canvas.create_window((0,0), window=self.inner, anchor="nw")

        self.canvas.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        self.load_orders()

    def load_orders(self):
        for w in self.inner.winfo_children():
            w.destroy()

        data, status = api.get_all_orders(session.token)

        if status != 200:
            messagebox.showerror("Error", "Failed to load orders")
            return

        for order in data["orders"]:
            frame = tk.Frame(self.inner, width=400, bd=1, relief="solid", padx=10, pady=10)
            frame.pack(fill="x", pady=5, padx=5)

            tk.Label(frame, text=f"Order #{order['order_id']} — {order['username']}", font=("Arial", 14)).pack(anchor="w")
            tk.Label(frame, text=f"Total: ${order['total_price']}").pack(anchor="w")
            tk.Label(frame, text=f"Status: {order['payment_status']}").pack(anchor="w")

            tk.Button(frame, text="Mark Paid", command=lambda oid=order["order_id"]: self.update_status(oid, "Paid")).pack(side="left", padx=5)
            tk.Button(frame, text="Mark Pending", command=lambda oid=order["order_id"]: self.update_status(oid, "Pending")).pack(side="left")

    def update_status(self, order_id, status):
        res, code = api.update_payment(session.token, order_id, status)
        if code != 200:
            messagebox.showerror("Error", res.get("error", "Failed"))
        else:
            messagebox.showinfo("Success", "Payment updated")
            self.load_orders()

    def back(self):
        self.frame.destroy()
        from screens.manager_home import ManagerHome
        ManagerHome(self.root)
