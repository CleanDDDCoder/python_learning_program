def greet(name):
    return f"Hello, {name}!"


def truncate(text, length):
    if len(text) <= length:
        return text
    return text[:length] + "..."


def count_words(text):
    return len(text.split())