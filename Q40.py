a = [1, 2, 3, 4, 5]
b = [4, 5, 6, 7, 8]
res = []
for n in a:
    if n in b:
        res.append(n)
print("Common elements:", res)
