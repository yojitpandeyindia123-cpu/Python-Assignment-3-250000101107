s = input("Enter a string:: ")
v = 0
c = 0
for ch in s.lower():
    if ch.isalpha():
        if ch in "aeiou":
            v += 1
        else:
            c += 1
print("Number of vowels:", v)
print("Number of consonants:", c)
