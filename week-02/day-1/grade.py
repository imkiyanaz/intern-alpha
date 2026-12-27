def grade(score):
    if score < 0 or score > 100:
        return "invalid"

    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "D"


for score in [95, 90, 89, 60, 59, 120]:
    print(score, grade(score))