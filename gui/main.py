import tkinter as tk
from screens.login_screen import LoginScreen
from screens.home_screen import HomeScreen

def open_home():
    HomeScreen(root)

root = tk.Tk()
root.title("Book Rental System")
root.geometry("600x525")

LoginScreen(root, open_home)

root.mainloop()
