# Q6. Write a program to count the total number of characters in a text file.
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\nWelcome to file handling.\n")

with open("sample.txt", "r") as f:
    content = f.read()
print("Total characters:", len(content))
