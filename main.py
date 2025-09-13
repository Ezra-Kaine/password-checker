import tkinter as tk
from tkinter import messagebox

def check_strength():
    password = entry.get()
    length = len(password)
    
    if length == 0:
        result.set("Please enter a password")
    elif length < 5:
        result.set("Weak Password")
    elif length < 8:
        result.set("Medium Password")
    else:
        result.set("Strong Password")

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("300x200")

tk.Label(root, text="Enter Password:").pack(pady=5)

entry = tk.Entry(root, show="*")
entry.pack(pady=5)

tk.Button(root, text="Check Strength", command=check_strength).pack(pady=5)

result = tk.StringVar()
tk.Label(root, textvariable=result, fg="blue").pack(pady=10)

root.mainloop()
