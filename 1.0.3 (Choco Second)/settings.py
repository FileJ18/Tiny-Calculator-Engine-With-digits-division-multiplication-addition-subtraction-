# settings.py
from tk import current_theme, set_bg_image

themes = {
    "dark": {
        "bg": "#2b2b2b",
        "fg": "#ffffff",
        "button_bg": "#3c3c3c",
        "button_hover": "#5a5a5a"
    },
    "light": {
        "bg": "#f0f0f0",
        "fg": "#000000",
        "button_bg": "#dcdcdc",
        "button_hover": "#c0c0c0"
    }
}

def set_theme(theme_name):
    if theme_name in themes:
        current_theme.update(themes[theme_name])

def custom_theme(bg="#ffffff", fg="#000000", button_bg="#dcdcdc", button_hover="#c0c0c0"):
    current_theme.update({
        "bg": bg,
        "fg": fg,
        "button_bg": button_bg,
        "button_hover": button_hover
    })

def set_background(image_path, master):
    return set_bg_image(image_path, master)
