import tkinter as tk
from utils.session import session
from tkinter import messagebox

class ManagerHome:
    def __init__(self, root):
        self.root = root

        self.frame = tk.Frame(root)
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="Manager Dashboard", font=("Arial", 22)).pack(pady=20)

        tk.Button(
            self.frame,
            text="View Inventory",
            width=20,
            command=self.open_inventory
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Add New Book",
            width=20,
            command=self.open_add_book
        ).pack(pady=10)
        
        tk.Button(
            self.frame, 
            text="View Orders", 
            width=20,
            command=self.open_orders
        ).pack(pady=10)

        tk.Button(
            self.frame,
            text="Logout",
            width=20,
            command=self.logout
        ).pack(pady=30)

    def open_inventory(self):
        self.frame.destroy()
        from screens.inventory_screen import InventoryScreen
        InventoryScreen(self.root)

    def open_add_book(self):
        self.frame.destroy()
        from screens.add_book_screen import AddBookScreen
        AddBookScreen(self.root)
        
    def open_orders(self):
        self.frame.destroy()
        from screens.orders_screen import OrdersScreen
        OrdersScreen(self.root)


    def logout(self):
        session.clear()
        self.frame.destroy()
        from screens.login_screen import LoginScreen
        from screens.home_screen import HomeScreen
        LoginScreen(self.root, lambda: HomeScreen(self.root))

