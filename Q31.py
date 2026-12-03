# Q31. Write a program to count the number of vowels in a text file.
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\n")

with open("sample.txt", "r") as f:
    content = f.read()
vowels = 0
for ch in content.lower():
    if ch in "aeiou":
        vowels += 1
print("Number of vowels in file:", vowels)
