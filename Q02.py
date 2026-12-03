# Q2. Write a program to read the entire contents of a file using the read() function.
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\nWelcome to file handling.\n")

with open("sample.txt", "r") as f:
    content = f.read()
print(content)
