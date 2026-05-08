# This is the learner's starting point for learning pytest parametrization.
# Write parametrized tests to make them pass.


def is_palindrome(text):
    """Check if a string is a palindrome (reads the same forwards and backwards).
    Ignore case and spaces.
    Example: is_palindrome("racecar") returns True
    Example: is_palindrome("hello") returns False
    Example: is_palindrome("A man a plan a canal") returns True
    """
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]


def fizzbuzz(n):
    """Return 'Fizz' if n is divisible by 3, 'Buzz' if divisible by 5,
    'FizzBuzz' if divisible by both, otherwise return the string representation.
    Example: fizzbuzz(3) returns "Fizz"
    Example: fizzbuzz(5) returns "Buzz"
    Example: fizzbuzz(15) returns "FizzBuzz"
    Example: fizzbuzz(7) returns "7"
    """
    if n % 15 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return str(n)