def menu_text():
    return (
        "1 unit converter\n"
        "2 tip calculator\n"
        "3 text stats\n"
        "q quit"
    )


def display_menu():
    for line in menu_text().splitlines():
        key, label = line.split(" ", 1)
        print(f"[{key}] {label.capitalize()}")