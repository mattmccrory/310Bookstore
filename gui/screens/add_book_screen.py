import tkinter as tk
from tkinter import messagebox
from api import API
from utils.session import session

api = API()

class AddBookScreen:
    def __init__(self, root):
        self.root = root

        self.frame = tk.Frame(root)
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="Add New Book", font=("Arial", 22)).pack(pady=20)

        fields = ["Title", "Author", "Buy Price", "Rent Price", "Stock"]
        self.entries = {}

        for f in fields:
            tk.Label(self.frame, text=f).pack()
            e = tk.Entry(self.frame)
            e.pack()
            self.entries[f] = e

        tk.Button(
            self.frame,
            text="Submit",
            command=self.submit_book
        ).pack(pady=20)

        tk.Button(
            self.frame,
            text="Back",
            command=self.back_to_manager
        ).pack(pady=5)

    def submit_book(self):
        try:
            data = {
                "title": self.entries["Title"].get(),
                "author": self.entries["Author"].get(),
                "buy_price": float(self.entries["Buy Price"].get()),
                "rent_price": float(self.entries["Rent Price"].get()),
                "stock": int(self.entries["Stock"].get()),
                "available": int(self.entries["Stock"].get())
            }
        except:
            messagebox.showerror("Error", "Invalid input.")
            return

        res = api.add_book(session.token, data)

        if "error" in res:
            messagebox.showerror("Error", res["error"])
        else:
            messagebox.showinfo("Success", "Book added successfully!")

        self.back_to_manager()

    def back_to_manager(self):
        self.frame.destroy()
        from screens.manager_home import ManagerHome
        ManagerHome(self.root)
