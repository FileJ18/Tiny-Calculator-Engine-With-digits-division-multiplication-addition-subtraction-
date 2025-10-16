import tkinter as tk
from tk import style_button, style_entry
import message as msg

# Themes
THEMES = {
    "light": {
        "bg": "#f5f5f5",
        "fg": "#000000",
        "button_bg": "#ffffff",
        "button_active": "#d0d0d0",
        "entry_bg": "#ffffff"
    },
    "dark": {
        "bg": "#2b2b2b",
        "fg": "#ffffff",
        "button_bg": "#444444",
        "button_active": "#666666",
        "entry_bg": "#333333"
    }
}
current_theme = THEMES["light"]

# Root window
root = tk.Tk()
root.title("Tiny Calculator")
root.configure(bg=current_theme["bg"])
root.resizable(False, False)

# Entry
entry = tk.Entry(root)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="we")
style_entry(entry, current_theme)

# Buttons
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

def on_click(char):
    if char == "=":
        expr = entry.get()
        allowed = "0123456789+-*/(). "
        if any(c not in allowed for c in expr):
            msg.show_invalid_symbols()
            entry.delete(0, tk.END)
            return
        try:
            result = eval(expr, {"__builtins__": None}, {})
            entry.delete(0, tk.END)
            entry.insert(0, str(result))
        except:
            msg.show_calc_error()
            entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, char)

# Build buttons
for r, row in enumerate(buttons, 1):
    for c, char in enumerate(row):
        btn = tk.Button(root, text=char, command=lambda ch=char: on_click(ch))
        btn.grid(row=r, column=c, padx=5, pady=5, sticky="nsew")
        style_button(btn, current_theme)

# Make grid expand properly
for i in range(4):
    root.grid_columnconfigure(i, weight=1)
for i in range(5):
    root.grid_rowconfigure(i, weight=1)

# Theme toggle example (press 't')
def toggle_theme(event=None):
    global current_theme
    current_theme = THEMES["dark"] if current_theme == THEMES["light"] else THEMES["light"]
    root.configure(bg=current_theme["bg"])
    style_entry(entry, current_theme)
    for widget in root.winfo_children():
        if isinstance(widget, tk.Button):
            style_button(widget, current_theme)

root.bind("t", toggle_theme)

root.mainloop()
