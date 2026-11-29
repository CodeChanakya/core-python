def letter_grade(marks):
    if marks >= 40:
        return "D"
    elif marks >= 60:
        return "C"
    elif marks >= 75:
        return "B"
    elif marks >= 90:
        return "A"
    return "F"

for marks in (95, 80, 65, 45, 10):
    print(marks, "->", letter_grade(marks))
