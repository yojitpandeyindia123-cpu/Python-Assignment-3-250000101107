t = (1, 2, 3)
try:
    t[0] = 10
except TypeError:
    print("Tuple elements cannot be changed")
res = (10,) + t[1:]
print("Original tuple:", t)
print("Modified tuple:", res)
