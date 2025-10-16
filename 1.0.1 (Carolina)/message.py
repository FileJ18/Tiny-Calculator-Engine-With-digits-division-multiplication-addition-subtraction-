from tkinter import messagebox

def show_invalid_symbols():
    messagebox.showerror(
        "Invalid Input",
        "The symbols are not mathematically correct math symbols."
    )

def show_calc_error():
    messagebox.showerror(
        "Calculation Error",
        "Error in calculation."
    )
