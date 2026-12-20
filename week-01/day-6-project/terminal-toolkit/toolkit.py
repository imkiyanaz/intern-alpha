from menu import display_menu
from router import route
from converter import convert
from parser import parse_request
from formatter import format_result


APP_NAME = "terminal-toolkit"
VERSION = "0.1.0"
LINE = "=" * 40


def banner():
    return "terminal-toolkit ready"


def unit_converter():
    print("--- Unit converter ---")
    print("Options: c2f, f2c, km2mi, mi2km, kg2lb, lb2kg")
    print("Example: c2f 100")

    text = input("Conversion: ").strip()

    if len(text.split()) == 1:
        text += " " + input("Value: ").strip()

    request = parse_request(text)

    if request is None:
        print("Invalid input. Use: c2f 100")
        return

    kind, value = request
    result = convert(kind, value)

    print(format_result(kind, value, result))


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