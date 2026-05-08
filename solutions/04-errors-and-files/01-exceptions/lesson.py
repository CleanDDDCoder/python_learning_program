def require_positive(number):
    if number <= 0:
        raise ValueError("number must be positive")
    return number


def safe_lookup(data, key):
    try:
        return data[key]
    except KeyError:
        return None
