# Q47. Write a program to check whether a specified path represents a file or directory.
import os
with open("sample.txt", "w") as f:
    f.write("Hello")

for path in ["sample.txt", ".", "missing_path"]:
    if os.path.isfile(path):
        print(path, "is a file")
    elif os.path.isdir(path):
        print(path, "is a directory")
    else:
        print(path, "does not exist")
