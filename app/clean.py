import json


def to_json(value):
    return json.dumps(value)


def classify(n: int) -> str:
    if n < 0:
        return "negative"
    return "non-negative"
