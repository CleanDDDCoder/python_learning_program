def square_all(numbers):
    return [number * number for number in numbers]


def short_words(words, max_length):
    return [word for word in words if len(word) <= max_length]
