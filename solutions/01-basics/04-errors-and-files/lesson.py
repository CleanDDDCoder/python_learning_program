def safe_divide(left, right):
    if right == 0:
        raise ValueError("Cannot divide by zero")
    return left / right


def parse_int(value):
    try:
        return int(value)
    except ValueError:
        return None
