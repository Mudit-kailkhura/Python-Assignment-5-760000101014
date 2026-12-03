# Q17. Write a program to copy the contents of one text file into another file.
with open("source.txt", "w") as f:
    f.write("This is the source file.\nIts content will be copied.\n")

with open("source.txt", "r") as src:
    content = src.read()
with open("copy.txt", "w") as dest:
    dest.write(content)
print("Content copied from source.txt to copy.txt")
with open("copy.txt", "r") as f:
    print(f.read())
