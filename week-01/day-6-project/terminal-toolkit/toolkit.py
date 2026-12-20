from menu import display_menu
from router import route


APP_NAME = "terminal-toolkit"
VERSION = "0.1.0"
LINE = "=" * 40


def banner():
    return "terminal-toolkit ready"


def unit_converter():
    print("--- Unit converter ---")
    print("Options: c2f, f2c, km2mi, mi2km, kg2lb, lb2kg")

    kind = input("Conversion: ").strip().lower()
    value = float(input("Value: "))

    if kind == "c2f":
        result = value * 9 / 5 + 32
        print(f"{value:.2f} C = {result:.2f} F")

    elif kind == "f2c":
        result = (value - 32) * 5 / 9
        print(f"{value:.2f} F = {result:.2f} C")

    elif kind == "km2mi":
        result = value * 0.621371
        print(f"{value:.2f} km = {result:.2f} mi")

    elif kind == "mi2km":
        result = value / 0.621371
        print(f"{value:.2f} mi = {result:.2f} km")

    elif kind == "kg2lb":
        result = value * 2.20462
        print(f"{value:.2f} kg = {result:.2f} lb")

    elif kind == "lb2kg":
        result = value / 2.20462
        print(f"{value:.2f} lb = {result:.2f} kg")

    else:
        print(f"Unknown conversion: {kind}")


def tip_calculator():
    print("--- Tip calculator ---")

    bill_input = input("Bill: ").strip().replace(",", "")
    bill = float(bill_input)

    tip_percent = int(input("Tip percent: "))
    people = int(input("People: "))

    if people <= 0:
        print("People must be greater than zero.")
        return

    tip = bill * tip_percent / 100
    total = bill + tip
    per_person = total / people

    print(f"Tip: {tip:,.2f}")
    print(f"Total: {total:,.2f}")
    print(f"Per person: {per_person:,.2f}")


def text_stats():
    print("--- Text stats ---")

    text = input("Text: ")

    chars_with_spaces = len(text)
    chars_no_spaces = len(text.replace(" ", ""))

    words = text.split()
    word_count = len(words)

    if word_count > 0:
        avg_word_length = chars_no_spaces / word_count
        longest_word = max(words, key=len)
    else:
        avg_word_length = 0
        longest_word = "N/A"

    sentences = (
        text.count(".")
        + text.count("!")
        + text.count("?")
    )

    reading_time = word_count / 200 * 60

    print(f"Chars (with spaces): {chars_with_spaces}")
    print(f"Chars (no spaces): {chars_no_spaces}")
    print(f"Words: {word_count}")
    print(f"Avg word length: {avg_word_length:.1f}")
    print(f"Longest word: {longest_word}")
    print(f"Sentences: {sentences}")
    print(f"Reading time: {reading_time:.1f} s")


def main():
    print(LINE)
    print(f"{APP_NAME + ' v' + VERSION:^40}")
    print(LINE)

    while True:
        print()
        display_menu()

        choice = input("> ")
        action = route(choice)

        if action == "converter":
            unit_converter()

        elif action == "tip":
            tip_calculator()

        elif action == "text":
            text_stats()

        elif action == "quit":
            print("Goodbye from terminal-toolkit. Keep shipping!")
            break

        else:
            print(f"'{choice.strip().lower()}' is not a valid option.")


if __name__ == "__main__":
    print(banner())
    main()
