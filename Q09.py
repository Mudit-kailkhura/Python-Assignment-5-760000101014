# Q9. Write a program to display only those lines of a file that contain a particular word.
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\nWelcome to file handling.\n")

word = input("Enter the word to search: ")
found = False
with open("sample.txt", "r") as f:
    for line in f:
        if word in line:
            print(line.strip())
            found = True
if not found:
    print("No line contains the word", word)
