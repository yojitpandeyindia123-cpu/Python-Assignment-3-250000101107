s = input("Enter a string:: ")
d = 0
a = 0
sp = 0
for ch in s:
    if ch.isdigit():
        d += 1
    elif ch.isalpha():
        a += 1
    else:
        sp += 1
print("Number of digits:", d)
print("Number of alphabets:", a)
print("Number of special characters:", sp)
