from engine import calculate
from stuff import sanitize

def run_terminal():
    print("Four Function Calculator")
    print("Type 'exit' to quit.\n")

    while True:
        expr = input(">>> ").strip()
        if expr.lower() == "exit":
            print("Goodbye.")
            break

        expr = sanitize(expr)
        if not expr:
            print("Error: invalid characters.")
            continue

        result = calculate(expr)
        print("Result:", result)
