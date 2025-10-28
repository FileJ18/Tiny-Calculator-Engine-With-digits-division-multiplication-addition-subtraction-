import tkinter as tk
from tkinter import messagebox, colorchooser, filedialog
from PIL import Image, ImageTk

# =======================
# Error messages
# =======================
def show_error(msg):
    messagebox.showerror("Error", msg)

def validate_expression(expr):
    allowed_chars = "0123456789+-*/(). "
    for ch in expr:
        if ch not in allowed_chars:
            show_error("The symbols are not mathematically correct math symbols.")
            return False
    return True

# =======================
# Theme functions
# =======================
def set_light_theme(root, entry, buttons):
    root.config(bg="#eee")
    entry.config(bg="#fff", fg="#000", insertbackground="#000")
    for btn in buttons:
        btn.config(bg="#ddd", fg="#000", activebackground="#ccc")

def set_dark_theme(root, entry, buttons):
    root.config(bg="#222")
    entry.config(bg="#333", fg="#eee", insertbackground="#eee")
    for btn in buttons:
        btn.config(bg="#444", fg="#fff", activebackground="#555")

def set_custom_theme(root, entry, buttons):
    bg = colorchooser.askcolor(title="Select background")[1]
    fg = colorchooser.askcolor(title="Select foreground")[1]
    if bg and fg:
        entry.config(bg=bg, fg=fg, insertbackground=fg)
        for btn in buttons:
            btn.config(bg=bg, fg=fg, activebackground=fg)

# =======================
# Wallpaper support
# =======================
def set_wallpaper(root, bg_label):
    choice = messagebox.askquestion("Wallpaper Type", "Do you want to use an image? (No = color only)")
    if choice == "yes":
        path = filedialog.askopenfilename(
            title="Select Wallpaper",
            filetypes=[("Image Files", "*.png *.jpg *.jpeg *.bmp *.webp *.avif")]
        )
        if not path:
            return
        try:
            img = Image.open(path)
            img = img.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            bg_label.config(image=photo)
            bg_label.image = photo
        except Exception as e:
            show_error(f"Failed to load wallpaper:\n{e}")
    else:
        color = colorchooser.askcolor(title="Select Wallpaper Color")[1]
        if color:
            bg_label.config(image="", bg=color)
