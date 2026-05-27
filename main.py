import tkinter as tk
import re
import random
import string

# Function to check password strength
def check_password():

    password = entry.get()

    strength = 0
    suggestions = []

    # Length Check
    if len(password) >= 8:
        strength += 1
    else:
        suggestions.append("Use at least 8 characters")

    # Uppercase Check
    if re.search(r"[A-Z]", password):
        strength += 1
    else:
        suggestions.append("Add uppercase letters")

    # Lowercase Check
    if re.search(r"[a-z]", password):
        strength += 1
    else:
        suggestions.append("Add lowercase letters")

    # Number Check
    if re.search(r"[0-9]", password):
        strength += 1
    else:
        suggestions.append("Add numbers")

    # Special Character Check
    if re.search(r"[!@#$%^&*]", password):
        strength += 1
    else:
        suggestions.append("Add special characters")

    # Display Result
    if strength <= 2:
        result_label.config(text="Weak Password", fg="red")
    elif strength <= 4:
        result_label.config(text="Medium Password", fg="orange")
    else:
        result_label.config(text="Strong Password", fg="green")

    suggestion_label.config(text="\n".join(suggestions))

# Function to generate strong password
def generate_password():

    characters = string.ascii_letters + string.digits + "!@#$%^&*"

    password = ''.join(random.choice(characters) for i in range(12))

    entry.delete(0, tk.END)
    entry.insert(0, password)

# GUI Window
root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("400x350")

# Title
title = tk.Label(root, text="Password Strength Analyzer",
                 font=("Arial", 16))
title.pack(pady=10)

# Password Entry
entry = tk.Entry(root, width=30, show="*")
entry.pack(pady=10)

# Check Button
check_btn = tk.Button(root, text="Check Strength",
                      command=check_password)
check_btn.pack(pady=5)

# Generate Button
generate_btn = tk.Button(root, text="Generate Password",
                         command=generate_password)
generate_btn.pack(pady=5)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)

# Suggestions
suggestion_label = tk.Label(root, text="", fg="gray")
suggestion_label.pack()

# Run App
root.mainloop()