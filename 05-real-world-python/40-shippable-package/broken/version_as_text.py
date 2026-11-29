print("'1.10.0' < '1.9.0' as text      :", "1.10.0" < "1.9.0")
print("(1, 10, 0) < (1, 9, 0) as numbers:", (1, 10, 0) < (1, 9, 0))
print("sorted as text   :", sorted(["1.9.0", "1.10.0", "1.2.0"]))
print("sorted as numbers:", sorted(["1.9.0", "1.10.0", "1.2.0"], key=lambda v: tuple(int(p) for p in v.split("."))))
