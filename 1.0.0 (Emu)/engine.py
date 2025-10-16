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
