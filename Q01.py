# Q1. Write a Python program to open an existing text file in read mode and display its contents.

# first create a sample file so that an existing file is available
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\nWelcome to file handling.\n")

f = open("sample.txt", "r")
print(f.read())
f.close()
