# Q7. Write a program to count the total number of lines in a text file.
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\nWelcome to file handling.\n")

with open("sample.txt", "r") as f:
    lines = f.readlines()
print("Total lines:", len(lines))
