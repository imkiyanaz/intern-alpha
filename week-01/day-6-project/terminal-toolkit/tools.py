import math
from guards import parse_number, parse_people

def tip_split(bill, percent, people):
    tip = bill * percent / 100
    total = bill + tip
    per_person = total / people

    return tip, total, per_person


def tip_report(bill_text, percent_text, people_text):
    bill = parse_number(bill_text)
    percent = parse_number(percent_text)
    people = parse_people(people_text)

    if bill is None or percent is None:
        return "error: not a number"

    if people is None:
        return "error: people must be a positive whole number"

    try:
        tip, total, per_person = tip_split(
            bill, percent, people
        )
    except OverflowError:
        return "error: not a number"

    if not math.isfinite(per_person):
        return "error: not a number"

    return f"per person: {per_person:.2f}"