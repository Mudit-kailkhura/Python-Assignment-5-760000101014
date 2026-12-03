# Q32. Write a program to count the number of uppercase and lowercase letters in a file.
with open("sample.txt", "w") as f:
    f.write("Python is Easy To Learn.\nPython Is Powerful.\n")

with open("sample.txt", "r") as f:
    content = f.read()
upper = 0
lower = 0
for ch in content:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
print("Uppercase letters:", upper)
print("Lowercase letters:", lower)
