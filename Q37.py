# Q37. Write a program to read a file and display only those lines that start with a particular character.
with open("sample.txt", "w") as f:
    f.write("Python is easy.\nJava is popular.\nPython is powerful.\nC is old.\n")

ch = input("Enter the starting character: ")
found = False
with open("sample.txt", "r") as f:
    for line in f:
        if line.startswith(ch):
            print(line.strip())
            found = True
if not found:
    print("No line starts with", ch)
