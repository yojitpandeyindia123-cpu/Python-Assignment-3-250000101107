s = input("Enter a sentence:: ")
res = ""
for w in s.split():
    if len(w) > len(res):
        res = w
print("Longest word:", res)
