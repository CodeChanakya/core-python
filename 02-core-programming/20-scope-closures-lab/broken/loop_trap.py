buttons = []
for label in ["Save", "Open", "Close"]:
    buttons.append(lambda: "You pressed " + label)

for button in buttons:
    print(button())
