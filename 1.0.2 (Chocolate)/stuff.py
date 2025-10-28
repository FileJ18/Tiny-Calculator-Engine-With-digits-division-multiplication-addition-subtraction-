def sanitize(expr):
    allowed = "0123456789+-*/. "
    for ch in expr:
        if ch not in allowed:
            return None
    return expr
