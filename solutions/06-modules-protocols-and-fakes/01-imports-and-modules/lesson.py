import json
import math


def circle_area(radius):
    return math.pi * radius * radius


def parse_json(payload):
    return json.loads(payload)
