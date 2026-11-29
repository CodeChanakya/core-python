import re

html = "<b>bold</b> and <i>italic</i>"
print("greedy :", re.findall(r"<.*>", html))
print("lazy   :", re.findall(r"<.*?>", html))
print("The greedy pattern swallowed everything between the first < and the last >.")
