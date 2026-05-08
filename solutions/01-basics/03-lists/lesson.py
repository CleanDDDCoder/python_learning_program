def first_and_last(items):
    return [items[0], items[-1]]


def count_even(numbers):
    count = 0
    for number in numbers:
        if number % 2 == 0:
            count += 1
    return count
