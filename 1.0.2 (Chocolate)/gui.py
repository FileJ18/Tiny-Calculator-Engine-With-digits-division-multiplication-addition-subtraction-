import tkinter as tk
from tkinter import filedialog, messagebox, colorchooser, ttk
from PIL import Image, ImageTk
import engine  # your calculate() and calculate_from_file()
import message as msg  # show_calc_error and show_invalid_symbols

# =============================
# Root window
# =============================
root = tk.Tk()
root.title("Tiny Calculator")
root.geometry("400x500")
root.minsize(300, 400)

# =============================
# Entry
# =============================
entry = tk.Entry(root, font=("Segoe UI", 18), justify="right", bd=5)
entry.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="we")

# =============================
# Wallpaper
# =============================
wallpaper_label = tk.Label(root)
wallpaper_label.place(x=0, y=0, relwidth=1, relheight=1)
wallpaper_label.lower()
wallpaper_img = None
wallpaper_path = None

def set_wallpaper():
    global wallpaper_path
    path = filedialog.askopenfilename(
        title="Select Wallpaper",
        filetypes=[("Image files", "*.png *.jpg *.jpeg *.webp *.avif")]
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
        msg.show_error(f"Failed to load wallpaper: {e}")

def clear_wallpaper():
    global wallpaper_img, wallpaper_path
    wallpaper_label.config(image="")
    wallpaper_img = None
    wallpaper_path = None

def on_resize(event):
    if wallpaper_path:
        load_wallpaper(wallpaper_path)

root.bind("<Configure>", on_resize)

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
# Theme helpers + fade
# =============================
fade_factor = 1.0  # 1.0 = full color, 0.5 = 50% faded

def blend_color(hex_color, factor):
    hex_color = hex_color.lstrip("#")
    if len(hex_color) == 3:
        hex_color = ''.join([ch*2 for ch in hex_color])
    if len(hex_color) != 6:
        return "#ffffff"
    r = int(hex_color[0:2], 16)
    g = int(hex_color[2:4], 16)
    b = int(hex_color[4:6], 16)
    r = int(r * factor + 255 * (1 - factor))
    g = int(g * factor + 255 * (1 - factor))
    b = int(b * factor + 255 * (1 - factor))
    return f"#{r:02x}{g:02x}{b:02x}"

def apply_theme(bg, fg, btn_bg, btn_active):
    root.config(bg=bg)
    entry.config(bg=bg, fg=fg, insertbackground=fg)
    for btn in buttons:
        btn.config(
            bg=blend_color(btn_bg, fade_factor),
            fg=blend_color(fg, fade_factor),
            activebackground=blend_color(btn_active, fade_factor)
        )

def set_light_theme(alpha=False):
    global fade_factor
    factor = 0.5 if alpha else 1.0
    fade_factor = factor
    apply_theme(blend_color("#eee", factor),
                blend_color("#000", factor),
                blend_color("#ddd", factor),
                blend_color("#ccc", factor))

def set_dark_theme(alpha=False):
    global fade_factor
    factor = 0.5 if alpha else 1.0
    fade_factor = factor
    apply_theme(blend_color("#222", factor),
                blend_color("#fff", factor),
                blend_color("#444", factor),
                blend_color("#555", factor))

def set_custom_theme():
    bg = colorchooser.askcolor(title="Select background")[1]
    fg = colorchooser.askcolor(title="Select foreground")[1]
    btn_bg = colorchooser.askcolor(title="Select button background")[1]
    btn_active = colorchooser.askcolor(title="Select button active")[1]
    if bg and fg and btn_bg and btn_active:
        apply_theme(bg, fg, btn_bg, btn_active)

# =============================
# Fade slider window
# =============================
def open_fade_slider():
    def slider_change(val):
        global fade_factor
        fade_factor = float(val)/100
        # re-apply last theme
        if current_theme == "light":
            set_light_theme(False)
        elif current_theme == "dark":
            set_dark_theme(False)
    slider_win = tk.Toplevel(root)
    slider_win.title("Button Fade")
    slider_win.geometry("300x80")
    tk.Label(slider_win, text="Button Fade % (50-100)").pack(pady=5)
    slider = ttk.Scale(slider_win, from_=50, to=100, orient="horizontal", command=slider_change)
    slider.set(fade_factor*100)
    slider.pack(fill="x", padx=10)

# =============================
# Menu
# =============================
menu = tk.Menu(root)
root.config(menu=menu)

file_menu = tk.Menu(menu, tearoff=0)
file_menu.add_command(label="Open .math file", command=open_math_file)
file_menu.add_command(label="Set Wallpaper", command=set_wallpaper)
file_menu.add_command(label="Clear Wallpaper", command=clear_wallpaper)
menu.add_cascade(label="File", menu=file_menu)

theme_menu = tk.Menu(menu, tearoff=0)
current_theme = "light"
theme_menu.add_command(label="Light", command=lambda: [set_light_theme(False), setattr(__import__("__main__"), 'current_theme', 'light')])
theme_menu.add_command(label="Dark", command=lambda: [set_dark_theme(False), setattr(__import__("__main__"), 'current_theme', 'dark')])
theme_menu.add_command(label="Light Fade", command=lambda: [set_light_theme(True), setattr(__import__("__main__"), 'current_theme', 'light')])
theme_menu.add_command(label="Dark Fade", command=lambda: [set_dark_theme(True), setattr(__import__("__main__"), 'current_theme', 'dark')])
theme_menu.add_command(label="Custom", command=set_custom_theme)
theme_menu.add_separator()
theme_menu.add_command(label="Fade Slider", command=open_fade_slider)
menu.add_cascade(label="Theme", menu=theme_menu)

# =============================
# Grid expand
# =============================
for i in range(4):
    root.columnconfigure(i, weight=1)
for i in range(5):
    root.rowconfigure(i, weight=1)

# Start default theme
set_light_theme(False)

root.mainloop()
