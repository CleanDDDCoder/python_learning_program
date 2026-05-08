def clamp(value, lower, upper):
    if value < lower:
        return lower
    if value > upper:
        return upper
    return value


def require_non_empty(text):
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("text is required")
    return cleaned
