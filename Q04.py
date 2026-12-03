# Q4. Write a program to read a file line by line using the readline() function.
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\nWelcome to file handling.\n")

with open("sample.txt", "r") as f:
    line = f.readline()
    while line:
        print(line.strip())
        line = f.readline()
