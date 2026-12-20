def parse_request(text):
    parts = text.split()

    if len(parts) != 2:
        return None

    kind = parts[0].lower()
    raw = parts[1]

    if not raw.replace("-", "", 1).replace(".", "", 1).isdigit():
        return None

    try:
        value = float(raw)
    except ValueError:
        return None

    return kind, value