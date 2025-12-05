import tkinter as tk
from tkinter import messagebox
from utils.session import session

class HomeScreen:
    def __init__(self, root):
        self.root = root

        # Create and store the frame (IMPORTANT)
        self.frame = tk.Frame(root)
        self.frame.pack(pady=40)

        tk.Label(self.frame, text="Welcome!", font=("Arial", 18)).pack()

        tk.Button(
            self.frame,
            text="Continue",
            command=self.load_role_home
        ).pack(pady=20)

    def load_role_home(self):
        # Destroy this screen first
        self.frame.destroy()

        if session.role == "customer":
            from screens.customer_home import CustomerHome
            CustomerHome(self.root)
        elif session.role == "manager":
            from screens.manager_home import ManagerHome
            ManagerHome(self.root)
        else:
            messagebox.showerror("Error", "Unknown user role.")
