import math


def parse_number(text):
    try:
        value = float(text.strip())
    except ValueError:
        return None

    if not math.isfinite(value):
        return None

    return value


def parse_people(text):
    text = text.strip()

    if not text.isdigit():
        return None

    try:
        people = int(text)
    except ValueError:
        return None

    if people <= 0:
        return None

    return people