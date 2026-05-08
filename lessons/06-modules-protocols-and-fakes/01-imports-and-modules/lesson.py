# This is the learner's starting point.
# Learn about Python imports and modules.


# Import the built-in `math` module and use its functions.
# math.sqrt(16) should return 4.0
# math.pi should return 3.141592653589793


# Import the `datetime` module and use the datetime class.
# datetime.datetime.now() should return the current date and time


# Import the `random` module and use randint.
# random.randint(1, 10) should return a random integer between 1 and 10


# Import the `os` module and use getcwd.
# os.getcwd() should return the current working directory


# Import the `json` module and use loads.
# json.loads('{"key": "value"}') should return {'key': 'value'}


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