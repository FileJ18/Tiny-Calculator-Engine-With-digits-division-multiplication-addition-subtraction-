import importlib.util
import sys
import os

# Force load local math.py
module_path = os.path.join(os.path.dirname(__file__), "math.py")
spec = importlib.util.spec_from_file_location("local_math", module_path)
local_math = importlib.util.module_from_spec(spec)
sys.modules["local_math"] = local_math
spec.loader.exec_module(local_math)

def operate(a, b, op):
    if op == "+": return local_math.add(a, b)
    if op == "-": return local_math.subtract(a, b)
    if op == "*": return local_math.multiply(a, b)
    if op == "/": return local_math.divide(a, b)
    return "Error: unknown operator"

def calculate(expression):
    expression = expression.replace(" ", "")
    num = ""
    op = ""
    a = None
    b = None

    for ch in expression:
        if ch in "0123456789.":
            num += ch
        elif ch in "+-*/":
            if a is None:
                a = float(num)
                num = ""
                op = ch
            else:
                b = float(num)
                num = ""
                a = operate(a, b, op)
                op = ch

    if num:
        b = float(num)
        return operate(a, b, op)

    return "Error: invalid expression"

def calculate_from_file(filepath):
    """
    Reads a .math file, extracts the expression between
    $start math and $end math, validates it, and calculates it.
    """
    try:
        with open(filepath, "r") as f:
            content = f.read()
        if "$start math" in content and "$end math" in content:
            expr = content.split("$start math")[1].split("$end math")[0].strip()
            if not validate_expression(expr):
                return "Error: The symbols are not mathematically correct math symbols."
            return calculate(expr)
        else:
            return "Error: No valid math expression found in file."
    except Exception as e:
        return f"Error: Failed to read file ({e})"

def validate_expression(expr):
    allowed = "0123456789+-*/(). "
    return all(c in allowed for c in expr)
