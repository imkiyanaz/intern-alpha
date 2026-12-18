APP_NAME = "terminal-toolkit"
VERSION = "0.1.0"
LINE = "=" * 40

print(LINE)
print(f"{APP_NAME + ' v' + VERSION:^40}")
print(LINE)

while True:
    print()
    print("[1] Unit converter")
    print("[2] Tip calculator")
    print("[3] Text stats")
    print("[q] Quit")

    choice = input("> ").strip().lower()

    if choice == "1":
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

    elif choice == "2":
        print("--- Tip calculator ---")

        bill = float(input("Bill: "))
        tip_percent = int(input("Tip percent: "))
        people = int(input("People: "))

        tip = bill * tip_percent / 100
        total = bill + tip
        per_person = total / people

        print(f"Tip: {tip:,.2f}")
        print(f"Total: {total:,.2f}")
        print(f"Per person: {per_person:,.2f}")

    elif choice == "3":
        print("--- Text stats ---")
        # TODO: Implement text statistics

    elif choice == "q":
        print("Goodbye from terminal-toolkit. Keep shipping!")
        break

    else:
        print(f"'{choice}' is not a valid option.")
