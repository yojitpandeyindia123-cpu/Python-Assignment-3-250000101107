s = input("Enter a string:: ")
c = 0
for ch in s.lower():
    if ch in "aeiou":
        c += 1
print("Number of vowels:", c)
