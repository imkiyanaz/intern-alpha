def convert(kind, value):
    if kind == "c2f":
        result = value * 9 / 5 + 32

    elif kind == "f2c":
        result = (value - 32) * 5 / 9

    elif kind == "km2mi":
        result = value * 0.621371

    elif kind == "mi2km":
        result = value / 0.621371

    elif kind == "kg2lb":
        result = value * 2.20462

    elif kind == "lb2kg":
        result = value / 2.20462

    else:
        return None

    return round(result, 2)