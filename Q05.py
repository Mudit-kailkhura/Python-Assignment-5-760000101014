# Q5. Write a program to read all lines of a file using the readlines() function.
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\nWelcome to file handling.\n")

with open("sample.txt", "r") as f:
    lines = f.readlines()
print(lines)
for line in lines:
    print(line.strip())
