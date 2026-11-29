def double(number: int) -> int:
    return number * 2


print("double(21)   :", double(21))
print("double('21') :", double("21"), "<- the hint says int, Python did not check")
print("double(2.5)  :", double(2.5), "<- also accepted")
print("double([1])  :", double([1]))
print("Hints are notes for people and tools. Only mypy turns them into checks.")
