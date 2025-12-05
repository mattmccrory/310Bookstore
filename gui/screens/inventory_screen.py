import tkinter as tk
from tkinter import messagebox
from api import API
from utils.session import session

api = API()

class InventoryScreen:
    def __init__(self, root):
        self.root = root

        self.frame = tk.Frame(root)
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="Inventory", font=("Arial", 20)).pack(pady=10)

        tk.Button(
            self.frame,
            text="Back",
            command=self.back_to_manager
        ).pack(pady=5)

        # Scrollable container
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

        self.load_inventory()

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def load_inventory(self):
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        data, status = api.get_books(session.token)

        if status != 200:
            messagebox.showerror("Error", "Failed to load inventory.")
            return

        for book in data.get("books", []):
            frame = tk.Frame(self.list_frame, bd=1, relief="solid", padx=10, pady=10)
            frame.pack(fill="x", pady=5, padx=10)

            tk.Label(frame, text=f"{book['title']} by {book['author']}", font=("Arial", 14)).pack(anchor="w")
            tk.Label(frame, text=f"Buy: ${book['buy_price']} | Rent: ${book['rent_price']}").pack(anchor="w")
            tk.Label(frame, text=f"Stock: {book['stock']} | Available: {book['available']}").pack(anchor="w")

            # ------ NEW BUTTONS HERE ------
            btn_frame = tk.Frame(frame)
            btn_frame.pack(anchor="e", pady=5)

            tk.Button(btn_frame, text="Edit", command=lambda b=book: self.edit_book(b)).pack(side="left", padx=5)
            tk.Button(btn_frame, text="Restock", command=lambda b=book: self.restock_book(b)).pack(side="left")
            # --------------------------------

    def edit_book(self, book):
        win = tk.Toplevel(self.root)
        win.title("Edit Book")
        win.geometry("300x350")

        fields = ["title", "author", "buy_price", "rent_price"]
        entries = {}

        for f in fields:
            tk.Label(win, text=f.capitalize()).pack()
            e = tk.Entry(win)
            e.insert(0, book[f])
            e.pack()
            entries[f] = e

        def save():
            data = {f: entries[f].get() for f in fields}
            data["buy_price"] = float(data["buy_price"])
            data["rent_price"] = float(data["rent_price"])
            data["stock"] = book["stock"]
            data["available"] = book["available"]

            res = api.update_book(session.token, book["id"], data)

            if "error" in res:
                messagebox.showerror("Error", res["error"])
            else:
                messagebox.showinfo("Success", "Book updated successfully.")
                self.load_inventory()

            win.destroy()

        tk.Button(win, text="Save", command=save).pack(pady=10)

    def restock_book(self, book):
        win = tk.Toplevel(self.root)
        win.title("Restock Book")
        win.geometry("250x150")

        tk.Label(win, text=f"Current Stock: {book['stock']}").pack(pady=5)

        tk.Label(win, text="Add Amount:").pack()
        amount_entry = tk.Entry(win)
        amount_entry.pack()

        def do_restock():
            try:
                add = int(amount_entry.get())
            except:
                messagebox.showerror("Error", "Invalid number.")
                return

            new_stock = book["stock"] + add
            new_available = book["available"] + add

            res = api.update_book(session.token, book["id"], {
                "title": book["title"],
                "author": book["author"],
                "buy_price": float(book["buy_price"]),
                "rent_price": float(book["rent_price"]),
                "stock": new_stock,
                "available": new_available
            })

            if "error" in res:
                messagebox.showerror("Error", res["error"])
            else:
                messagebox.showinfo("Success", "Book restocked.")
                self.load_inventory()

            win.destroy()

        tk.Button(win, text="Submit", command=do_restock).pack(pady=10)

    def back_to_manager(self):
        self.frame.destroy()
        from screens.manager_home import ManagerHome
        ManagerHome(self.root)
