import tkinter as tk
from tkinter import messagebox
from api import API
from utils.session import session

api = API()

class LoginScreen:
    def __init__(self, root, open_home):
        self.root = root
        self.open_home = open_home

        self.frame = tk.Frame(root)
        self.frame.pack(pady=40)

        tk.Label(self.frame, text="Login", font=("Arial", 18)).pack()

        tk.Label(self.frame, text="Username").pack()
        self.username_entry = tk.Entry(self.frame)
        self.username_entry.pack()

        tk.Label(self.frame, text="Password").pack()
        self.password_entry = tk.Entry(self.frame, show="*")
        self.password_entry.pack()

        tk.Button(
            self.frame,
            text="Login",
            command=self.login
        ).pack(pady=10)
        
        tk.Button(
            self.frame,
            text="Create Account",
            command=self.open_register
        ).pack(pady=10)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        data, status = api.login(username, password)

        if status != 200 or "user" not in data:
            messagebox.showerror(
                "Error",
            data.get("error", "Login failed. Check username and password.")
            )
            return

        # Save session info
        session.token = data["token"]
        session.role = data["user"]["role"]
        session.user = data["user"]

        messagebox.showinfo("Success", "Login successful!")

        # Move to next screen
        self.frame.destroy()
        self.open_home()
        
    def open_register(self):
        self.frame.destroy()
        from screens.register_screen import RegisterScreen
        RegisterScreen(self.root, self.open_home)