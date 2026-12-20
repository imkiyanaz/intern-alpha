def route(choice):
    choice = choice.strip().lower()

    if choice == "1":
        return "converter"
    elif choice == "2":
        return "tip"
    elif choice == "3":
        return "text"
    elif choice == "q":
        return "quit"
    else:
        return "unknown"