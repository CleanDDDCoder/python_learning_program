def sum_numbers(numbers):
    total = 0
    for number in numbers:
        total += number
    return total


def countdown(start):
    return list(range(start, -1, -1))
