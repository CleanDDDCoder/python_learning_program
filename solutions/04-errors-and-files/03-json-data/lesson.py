import json


def user_name_from_json(payload):
    data = json.loads(payload)
    return data["name"]


def to_json_record(name, score):
    return json.dumps({"name": name, "score": score}, sort_keys=True)
