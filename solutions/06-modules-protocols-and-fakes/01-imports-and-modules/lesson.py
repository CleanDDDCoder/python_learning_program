# This is the solution for the imports and modules lesson.


def get_square_root(number):
    """Return the square root of a number using the math module."""
    import math
    return math.sqrt(number)


def get_current_time():
    """Return the current datetime using the datetime module."""
    import datetime
    return datetime.datetime.now()


def get_random_number(min_val, max_val):
    """Return a random number between min_val and max_val using the random module."""
    import random
    return random.randint(min_val, max_val)


def get_current_directory():
    """Return the current working directory using the os module."""
    import os
    return os.getcwd()


def parse_json(json_string):
    """Parse a JSON string using the json module."""
    import json
    return json.loads(json_string)