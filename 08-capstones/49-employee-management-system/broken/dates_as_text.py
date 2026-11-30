from datetime import date

hired_text = ["2020-12-01", "2021-03-15", "2021-3-5"]            # one of them has no leading zero

print("sorted as text :", sorted(hired_text), "<- March 5th sorts after March 15th")
print("sorted as dates:", sorted(date.fromisoformat(text) if len(text) == 10 else date(*map(int, text.split("-"))) for text in hired_text))
try:
    print(date.fromisoformat("2021-3-5"))
except ValueError as error:
    print("parsing '2021-3-5' as ISO fails:", type(error).__name__)
print("Keep real dates inside the program, and write them as ISO text (YYYY-MM-DD) only at the edge.")
