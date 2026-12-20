def format_result(kind, value, result):
    if result is None:
        return f"unknown conversion: {kind}"

    units = {
        "c2f": ("C", "F"),
        "f2c": ("F", "C"),
        "km2mi": ("km", "mi"),
        "mi2km": ("mi", "km"),
        "kg2lb": ("kg", "lb"),
        "lb2kg": ("lb", "kg")
    }

    if kind not in units:
        return f"unknown conversion: {kind}"

    source, target = units[kind]

    return f"{value:.2f} {source} = {result:.2f} {target}"