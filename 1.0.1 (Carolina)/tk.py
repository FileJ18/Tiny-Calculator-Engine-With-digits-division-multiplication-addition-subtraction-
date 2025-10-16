import tkinter as tk
from tkinter import messagebox, colorchooser

# =======================
# Helper functions
# =======================
def show_error(msg):
    messagebox.showerror("Error", msg)

def validate_expression(expr):
    allowed_chars = "0123456789+-*/()."
    for ch in expr:
        if ch not in allowed_chars:
            show_error("The symbols are not mathematically correct math symbols.")
            return False
    return True

def calculate_expr():
    expr = entry.get()
    if not validate_expression(expr):
        return
    try:
        result = eval(expr)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception:
        show_error("The symbols are not mathematically correct math symbols.")

def set_dark_theme():
    root.config(bg="#222")
    entry.config(bg="#333", fg="#eee", insertbackground="#eee")
    for btn in buttons:
        btn.config(bg="#444", fg="#fff", activebackground="#555")

def set_light_theme():
    root.config(bg="#eee")
    entry.config(bg="#fff", fg="#000", insertbackground="#000")
    for btn in buttons:
        btn.config(bg="#ddd", fg="#000", activebackground="#ccc")

def set_custom_theme():
    bg = colorchooser.askcolor(title="Select background")[1]
    fg = colorchooser.askcolor(title="Select foreground")[1]
    if bg and fg:
        root.config(bg=bg)
        entry.config(bg=bg, fg=fg, insertbackground=fg)
        for btn in buttons:
            btn.config(bg=bg, fg=fg, activebackground=fg)

# =======================
# Main Window
# =======================
root = tk.Tk()
root.title("Tiny Calculator")

# Try to set icon
try:
    root.iconbitmap("icon.ico")
except Exception as e:
    print("Could not load icon:", e)

# Entry
entry = tk.Entry(root, font=("Segoe UI", 18), justify="right", bd=5)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="we")

# Buttons
buttons = []
btn_texts = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

for r, row in enumerate(btn_texts, 1):
    for c, text in enumerate(row):
        btn = tk.Button(root, text=text, font=("Segoe UI", 16), width=5, height=2)
        btn.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")
        buttons.append(btn)
        if text == "=":
            btn.config(command=calculate_expr)
        else:
            btn.config(command=lambda t=text: entry.insert(tk.END, t))

# Settings menu
menu = tk.Menu(root)
theme_menu = tk.Menu(menu, tearoff=0)
theme_menu.add_command(label="Light", command=set_light_theme)
theme_menu.add_command(label="Dark", command=set_dark_theme)
theme_menu.add_command(label="Custom", command=set_custom_theme)
menu.add_cascade(label="Theme", menu=theme_menu)
root.config(menu=menu)

# Make grid expand nicely
for i in range(4):
    root.columnconfigure(i, weight=1)
for i in range(5):
    root.rowconfigure(i, weight=1)

# Start default theme
set_light_theme()

root.mainloop()
