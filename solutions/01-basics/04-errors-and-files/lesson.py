def read_file_content(filepath):
    """Read and return the content of a file."""
    try:
        with open(filepath, 'r') as f:
            return f.read()
    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {filepath}")


def safe_divide(a, b):
    """Return the result of dividing a by b."""
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def parse_int(value):
    """Try to convert the value to an integer."""
    try:
        return int(value)
    except (ValueError, TypeError):
        return None