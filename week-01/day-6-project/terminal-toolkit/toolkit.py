while True:
    print("=" * 40)
    print(" terminal-toolkit v0.1.0")
    print("=" * 40)

    print("[1] Unit converter")
    print("[2] Tip calculator")
    print("[3] Text stats")
    print("[q] Quit")

    choice = input("> ").strip().lower()

    if choice == "1":
        print("Unit converter")

    elif choice == "2":
        print("Tip calculator")

    elif choice == "3":
        print("Text stats")

    elif choice == "q":
        print("Goodbye!")
        break

    else:
        print("Invalid option.")

    print()

