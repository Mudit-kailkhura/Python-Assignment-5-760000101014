# Q41. Write a program to check whether a specified file exists using standard file-related functions.
import os
with open("sample.txt", "w") as f:
    f.write("Hello")

filename = "sample.txt"
if os.path.exists(filename):
    print(filename, "exists")
else:
    print(filename, "does not exist")
print("missing.txt exists?", os.path.exists("missing.txt"))
print("Is sample.txt a file?", os.path.isfile(filename))
