def run_case(fn, text):
    try:
        result = fn(text)
        return f"PASS [{text}] -> {result}"
    except Exception:
        return f"FAIL [{text}]"


def run_all(fn, cases):
    results = []

    for text in cases:
        results.append(run_case(fn, text))

    return results