import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import os
import threading

def verify():
    if user.get() == "Nithin" and password.get() == "1234":
        messagebox.showinfo("Success", "Welcome to Nithin AI!")
        # destroy the login window first
        window.destroy()
        # start the assistant directly (not in a thread, so it runs to completion)
        try:
            import main
            main.start_ai(use_keyboard=False)
        except Exception as e:
            print(f"Error starting AI: {e}")
            messagebox.showerror("Error", f"Error starting AI: {e}")
    else:
        messagebox.showerror("Error", "Invalid Login Credentials")

window = tk.Tk()
window.title("Nithin AI Login")
window.geometry("600x350")
window.resizable(False, False)

# ---- Background Image (load from script dir or fall back) ----
script_dir = os.path.dirname(os.path.abspath(__file__))
bg_path = os.path.join(script_dir, "background.jpg")
try:
    bg_img = Image.open(bg_path)
    bg_img = bg_img.resize((600, 350))
    bg = ImageTk.PhotoImage(bg_img)
    bg_label = tk.Label(window, image=bg)
    bg_label.image = bg
    bg_label.place(x=0, y=0, relwidth=1, relheight=1)
except FileNotFoundError:
    print(f"Warning: background image not found at {bg_path}. Continuing without background image.")
    window.configure(bg="#f0f0f0")
except Exception as e:
    print(f"Error loading background image: {e}")
    window.configure(bg="#f0f0f0")

# ---- Glass Panel ----
panel = tk.Frame(window, bg="#ffffff")   # white background
panel.place(relx=0.5, rely=0.5, anchor="center", width=330, height=250)

# ---- Title ----
tk.Label(panel, text="NITHIN AI LOGIN", font=("Segoe UI", 16, "bold"), bg="#ffffff").place(x=70, y=15)

# ---- Username ----
# Username label
tk.Label(panel, text="Username", font=("Segoe UI", 11), bg="#ffffff").place(x=40, y=75)
user = tk.Entry(panel, font=("Segoe UI", 11), width=22, bd=2)
user.place(x=120, y=75)

# ---- Password ----
tk.Label(panel, text="Password", font=("Segoe UI", 11), bg="#ffffff").place(x=40, y=115)
password = tk.Entry(panel, font=("Segoe UI", 11), width=22, show="*", bd=2)
password.place(x=120, y=115)

# ---- Login Button ----
tk.Button(panel, text="LOGIN", command=verify, font=("Segoe UI", 11, "bold"),
          bg="#0078ff", fg="white", width=18, relief="flat", cursor="hand2").place(x=75, y=165)

window.mainloop()
