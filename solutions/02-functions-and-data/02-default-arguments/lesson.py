def format_name(first, last=""):
    if last:
        return f"{first} {last}"
    return first


def repeat_word(word, times=2):
    return [word] * times
