# This is the learner's starting point.
# Implement string operations to make the tests pass.


def greet(name):
    # TODO: Return "Hello, [name]!" where name is the parameter.
    # Example: greet("Alice") should return "Hello, Alice!"
    return f"Hello, {name}!"


def truncate(text, length):
    # TODO: Return the text truncated to the given length.
    # If text is shorter than length, return it unchanged.
    # Example: truncate("Hello World", 5) should return "Hello..."
    if len(text) <= length:
        return text
    return text[:length] + "..."


def count_words(text):
    # TODO: Return the number of words in the text.
    # Words are separated by spaces.
    # Example: count_words("Hello World") should return 2
    if not text:
        return 0
    return len(text.split())