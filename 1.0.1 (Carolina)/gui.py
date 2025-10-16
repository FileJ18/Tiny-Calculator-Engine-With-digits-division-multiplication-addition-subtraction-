import tkinter as tk
from tkinter import filedialog, messagebox, colorchooser
import engine  # engine.py with calculate() and calculate_from_file()
import message as msg  # show_calc_error and show_invalid_symbols

# =============================
# Root window
# =============================
root = tk.Tk()
root.title("Tiny Calculator")
root.resizable(False, False)

# =============================
# Entry
# =============================
entry = tk.Entry(root, font=("Segoe UI", 18), justify="right", bd=5)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="we")

# =============================
# Helper functions
# =============================
def on_click(char):
    if char == "=":
        expr = entry.get()
        allowed = "0123456789+-*/(). "
        if any(c not in allowed for c in expr):
            msg.show_invalid_symbols()
            entry.delete(0, tk.END)
            return
        try:
            result = engine.calculate(expr)
            entry.delete(0, tk.END)
            entry.insert(0, str(result))
        except Exception:
            msg.show_calc_error()
            entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, char)

def open_math_file():
    path = filedialog.askopenfilename(
        title="Open .math file",
        filetypes=[("Math Files", "*.math")]
    )
    if not path:
        return
    try:
        result = engine.calculate_from_file(path)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception as e:
        msg.show_calc_error()
        print("Error opening .math file:", e)

# =============================
# Buttons
# =============================
buttons_layout = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

buttons = []
for r, row in enumerate(buttons_layout, 1):
    for c, char in enumerate(row):
        btn = tk.Button(root, text=char, font=("Segoe UI", 16), width=5, height=2,
                        command=lambda ch=char: on_click(ch))
        btn.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")
        buttons.append(btn)

# =============================
# Theme functions
# =============================
current_theme = "light"

def set_light_theme():
    global current_theme
    current_theme = "light"
    root.config(bg="#eee")
    entry.config(bg="#fff", fg="#000", insertbackground="#000")
    for btn in buttons:
        btn.config(bg="#ddd", fg="#000", activebackground="#ccc")

def set_dark_theme():
    global current_theme
    current_theme = "dark"
    root.config(bg="#222")
    entry.config(bg="#333", fg="#eee", insertbackground="#eee")
    for btn in buttons:
        btn.config(bg="#444", fg="#fff", activebackground="#555")

def set_custom_theme():
    bg = colorchooser.askcolor(title="Select background")[1]
    fg = colorchooser.askcolor(title="Select foreground")[1]
    if bg and fg:
        root.config(bg=bg)
        entry.config(bg=bg, fg=fg, insertbackground=fg)
        for btn in buttons:
            btn.config(bg=bg, fg=fg, activebackground=fg)

# =============================
# Menu
# =============================
menu = tk.Menu(root)
root.config(menu=menu)

# File menu
file_menu = tk.Menu(menu, tearoff=0)
file_menu.add_command(label="Open .math file", command=open_math_file)
menu.add_cascade(label="File", menu=file_menu)

# Theme menu
theme_menu = tk.Menu(menu, tearoff=0)
theme_menu.add_command(label="Light", command=set_light_theme)
theme_menu.add_command(label="Dark", command=set_dark_theme)
theme_menu.add_command(label="Custom", command=set_custom_theme)
menu.add_cascade(label="Theme", menu=theme_menu)

# =============================
# Make grid expand properly
# =============================
for i in range(4):
    root.columnconfigure(i, weight=1)
for i in range(5):
    root.rowconfigure(i, weight=1)

# Start default theme
set_light_theme()

root.mainloop()
