# Q3. Write a program to read only the first 10 characters from a file.
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\nWelcome to file handling.\n")

with open("sample.txt", "r") as f:
    print("First 10 characters:", f.read(10))
