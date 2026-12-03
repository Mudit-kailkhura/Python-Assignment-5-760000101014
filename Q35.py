# Q35. Write a program to search for a specific word in a file and display whether it exists.
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\n")

word = input("Enter the word to search: ")
with open("sample.txt", "r") as f:
    content = f.read()
if word in content:
    print(word, "exists in the file")
else:
    print(word, "does not exist in the file")
