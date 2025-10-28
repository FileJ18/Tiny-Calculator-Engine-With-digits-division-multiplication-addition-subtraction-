import tkinter as tk
from tkinter import filedialog, colorchooser
from PIL import Image, ImageTk
import os
import engine  # engine.py with calculate() and calculate_from_file()
import message as msg  # show_calc_error and show_invalid_symbols

# ==============================
# Root window
# ==============================
root = tk.Tk()
root.title("Tiny Calculator")
root.geometry("400x500")
root.minsize(300, 400)

# ==============================
# Wallpaper
# ==============================
wallpaper_label = tk.Label(root)
wallpaper_label.place(x=0, y=0, relwidth=1, relheight=1)
wallpaper_label.lower()
wallpaper_img = None
wallpaper_path = None

def auto_load_wallpaper():
    global wallpaper_img, wallpaper_path
    wallpapers_dir = os.path.join(os.getcwd(), "Wallpapers")
    if not os.path.exists(wallpapers_dir):
        os.makedirs(wallpapers_dir)
        return
    image_files = [
        os.path.join(wallpapers_dir, f)
        for f in os.listdir(wallpapers_dir)
        if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp", ".bmp", ".gif"))
    ]
    if not image_files:
        return
    wallpaper_path = max(image_files, key=os.path.getmtime)
    load_wallpaper(wallpaper_path)

def set_wallpaper():
    global wallpaper_path
    path = filedialog.askopenfilename(
        title="Select Wallpaper",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.webp *.avif *.bmp")]
    )
    if path:
        wallpaper_path = path
        load_wallpaper(path)

def load_wallpaper(path):
    global wallpaper_img
    try:
        img = Image.open(path)
        img = img.resize((root.winfo_width(), root.winfo_height()), Image.Resampling.LANCZOS)
        wallpaper_img = ImageTk.PhotoImage(img)
        wallpaper_label.config(image=wallpaper_img)
        wallpaper_label.lower()
    except Exception as e:
        msg.show_calc_error()

def clear_wallpaper():
    global wallpaper_img, wallpaper_path
    wallpaper_label.config(image="")
    wallpaper_img = None
    wallpaper_path = None

def on_resize(event):
    if wallpaper_path:
        load_wallpaper(wallpaper_path)

root.bind("<Configure>", on_resize)

# ==============================
# Entry
# ==============================
entry = tk.Entry(root, font=("Segoe UI", 18), justify="right", bd=5)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="we")

# ==============================
# Buttons
# ==============================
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

# ==============================
# Helper functions
# ==============================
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
    except Exception:
        msg.show_calc_error()

# ==============================
# Theme helpers
# ==============================
bg_color = "#eeeeee"
fg_color = "#000000"
btn_color = "#dddddd"
btn_active = "#cccccc"
current_factor = 1.0  # 1.0 = full color

def blend_color(hex_color, factor):
    hex_color = hex_color.lstrip("#")
    if len(hex_color) == 3:
        hex_color = ''.join([ch * 2 for ch in hex_color])
    if len(hex_color) != 6:
        return "#ffffff"
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    r = int(r * factor + 255 * (1 - factor))
    g = int(g * factor + 255 * (1 - factor))
    b = int(b * factor + 255 * (1 - factor))
    return f"#{r:02x}{g:02x}{b:02x}"

def apply_theme_with_fade(factor):
    root.config(bg=blend_color(bg_color, factor))
    entry.config(bg=blend_color(bg_color, factor), fg=blend_color(fg_color, factor), insertbackground=blend_color(fg_color, factor))
    for btn in buttons:
        btn.config(bg=blend_color(btn_color, factor), fg=blend_color(fg_color, factor), activebackground=blend_color(btn_active, factor))

def set_light_theme(fade=False):
    global bg_color, fg_color, btn_color, btn_active, current_factor
    bg_color = "#eeeeee"
    fg_color = "#000000"
    btn_color = "#dddddd"
    btn_active = "#cccccc"
    current_factor = 0.5 if fade else 1.0
    apply_theme_with_fade(current_factor)

def set_dark_theme(fade=False):
    global bg_color, fg_color, btn_color, btn_active, current_factor
    bg_color = "#222222"
    fg_color = "#ffffff"
    btn_color = "#444444"
    btn_active = "#555555"
    current_factor = 0.5 if fade else 1.0
    apply_theme_with_fade(current_factor)

def set_custom_theme_immediate():
    global bg_color, fg_color, btn_color, btn_active, current_factor
    bg_color = "#222222"
    fg_color = "#ffffff"
    btn_color = "#444444"
    btn_active = "#555555"
    current_factor = 1.0
    apply_theme_with_fade(current_factor)

fade_window = None
def open_fade_slider():
    global fade_window
    if fade_window and tk.Toplevel.winfo_exists(fade_window):
        fade_window.lift()
        return
    fade_window = tk.Toplevel(root)
    fade_window.title("Adjust Fade")
    fade_window.geometry("300x100")
    fade_window.resizable(False, False)
    tk.Label(fade_window, text="Fade (%)").pack(pady=5)
    slider = tk.Scale(fade_window, from_=50, to=100, orient="horizontal", length=250)
    slider.set(int(current_factor * 100))
    slider.pack()
    def apply_fade():
        global current_factor
        current_factor = slider.get() / 100
        apply_theme_with_fade(current_factor)
    tk.Button(fade_window, text="Apply", command=apply_fade).pack(pady=5)

# ==============================
# Menu
# ==============================
menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu, tearoff=0)
file_menu.add_command(label="Open .math file", command=open_math_file)
file_menu.add_command(label="Set Wallpaper", command=set_wallpaper)
file_menu.add_command(label="Clear Wallpaper", command=clear_wallpaper)
menu.add_cascade(label="File", menu=file_menu)

theme_menu = tk.Menu(menu, tearoff=0)
theme_menu.add_command(label="Light", command=lambda: set_light_theme(False))
theme_menu.add_command(label="Dark", command=lambda: set_dark_theme(False))
theme_menu.add_command(label="Light Fade", command=lambda: set_light_theme(True))
theme_menu.add_command(label="Dark Fade", command=lambda: set_dark_theme(True))
theme_menu.add_command(label="Custom Dark", command=set_custom_theme_immediate)
theme_menu.add_command(label="Fade Slider", command=open_fade_slider)
menu.add_cascade(label="Theme", menu=theme_menu)

# ==============================
# Grid expand
# ==============================
for i in range(4):
    root.columnconfigure(i, weight=1)
for i in range(5):
    root.rowconfigure(i, weight=1)

# ==============================
# Startup
# ==============================
auto_load_wallpaper()
set_light_theme(False)

root.mainloop()
