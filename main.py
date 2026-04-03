import random
import string
import pyperclip
import tkinter as tk
from tkinter import messagebox


password_history = []

def generate_password(length, use_upper=True, use_lower=True, use_digits=True, use_symbol=True, copy_to_clipboard=False):
    characters = ''
    
    if use_upper:
        characters += string.ascii_uppercase
    if use_lower:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_symbol:
        characters += string.punctuation
        
    if not characters:
        return "Error: No characters selected"
    
    password = ''.join(random.choice(characters) for _ in range(length))
    
    if copy_to_clipboard:
        pyperclip.copy(password)
        
    return password


def strength_checker(password):
    length = len(password)
    
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digits = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)
    
    score = 0
    
    if length >= 8:
        score += 1
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digits:
        score += 1
    if has_symbol:
        score += 1

    if score <= 2:
        strength = "Weak"
    elif score == 3:
        strength = "Moderate"
    else:
        strength = "Strong"
        
    return score, strength



def update_history():
    history_text.delete("1.0", tk.END)
    for i, pwd in enumerate(password_history, start=1):
        history_text.insert(tk.END, f"{i}. {pwd}\n")


def generate():
    try:
        length = int(length_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")
        return

    password = generate_password(
        length,
        use_upper=upper_var.get(),
        use_lower=lower_var.get(),
        use_digits=digit_var.get(),
        use_symbol=symbol_var.get(),
        copy_to_clipboard=copy_var.get()
    )

    if password.startswith("Error"):
        messagebox.showerror("Error", password)
        return

    
    password_history.append(password)

    
    if len(password_history) > 5:
        password_history.pop(0)

    update_history()

    score, strength = strength_checker(password)
    bar = "█" * score + "-" * (5 - score)

    password_label.config(text=f"Generated Password: {password}")
    strength_label.config(text=f"Strength: {strength}")
    meter_label.config(text=f"Strength Meter: [{bar}] ({score}/5)")

    if copy_var.get():
        messagebox.showinfo("Copied", "Password copied to clipboard!")



def clear_history():
    password_history.clear()
    update_history()


root = tk.Tk()
root.title("Password Generator")
root.geometry("400x600")


tk.Label(root, text="Password Generator", font=("Arial", 16, "bold")).pack(pady=10)


tk.Label(root, text="Enter Password Length").pack()
length_entry = tk.Entry(root)
length_entry.pack(pady=5)


upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
digit_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Include Uppercase", variable=upper_var).pack()
tk.Checkbutton(root, text="Include Lowercase", variable=lower_var).pack()
tk.Checkbutton(root, text="Include Digits", variable=digit_var).pack()
tk.Checkbutton(root, text="Include Symbols", variable=symbol_var).pack()


copy_var = tk.BooleanVar()
tk.Checkbutton(root, text="Copy to Clipboard", variable=copy_var).pack(pady=5)


tk.Button(root, text="Generate Password", command=generate, bg="blue", fg="white").pack(pady=10)


password_label = tk.Label(root, text="Generated Password: ")
password_label.pack(pady=5)

strength_label = tk.Label(root, text="Strength: ")
strength_label.pack(pady=5)

meter_label = tk.Label(root, text="Strength Meter: ")
meter_label.pack(pady=5)



tk.Label(root, text="Password History (Last 5)").pack(pady=5)

history_text = tk.Text(root, height=6, width=40)
history_text.pack()

tk.Button(root, text="Clear History", command=clear_history).pack(pady=5)


root.mainloop()