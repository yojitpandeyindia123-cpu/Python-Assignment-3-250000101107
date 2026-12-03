nums = [1, 2, 3, 4, 5, 6, 7]
e = 0
o = 0
for n in nums:
    if n % 2 == 0:
        e += 1
    else:
        o += 1
print("Number of even elements:", e)
print("Number of odd elements:", o)
