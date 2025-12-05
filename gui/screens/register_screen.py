import tkinter as tk
from tkinter import messagebox
from api import API

api = API()

class RegisterScreen:
    def __init__(self, root, open_home):
        self.root = root
        self.open_home = open_home

        self.frame = tk.Frame(root)
        self.frame.pack(fill="both", expand=True)

        tk.Label(self.frame, text="Create Account", font=("Arial", 20)).pack(pady=20)

        form = tk.Frame(self.frame)
        form.pack(pady=10)

        tk.Label(form, text="Username:").grid(row=0, column=0, sticky="e")
        self.username_entry = tk.Entry(form)
        self.username_entry.grid(row=0, column=1)

        tk.Label(form, text="Email:").grid(row=1, column=0, sticky="e")
        self.email_entry = tk.Entry(form)
        self.email_entry.grid(row=1, column=1)

        tk.Label(form, text="Password:").grid(row=2, column=0, sticky="e")
        self.password_entry = tk.Entry(form, show="*")
        self.password_entry.grid(row=2, column=1)

        tk.Button(
            self.frame,
            text="Register",
            command=self.register_user
        ).pack(pady=15)

        tk.Button(
            self.frame,
            text="Back to Login",
            command=self.back_to_login
        ).pack()

    def register_user(self):
        username = self.username_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.password_entry.get().strip()

        if not username or not email or not password:
            messagebox.showerror("Error", "All fields are required.")
            return

        payload = {
            "username": username,
            "email": email,
            "password": password
        }

        data, status = api.register_user(payload)

        if status != 200:
            messagebox.showerror("Error", data.get("error", "Registration failed"))
            return

        messagebox.showinfo("Success", "Account created! You may now log in.")
        self.back_to_login()

    def back_to_login(self):
        self.frame.destroy()
        from screens.login_screen import LoginScreen
        LoginScreen(self.root, self.open_home)
