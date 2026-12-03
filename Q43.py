# Q43. Write a program to rename an existing file using the os module.
import os
with open("old_name.txt", "w") as f:
    f.write("This file will be renamed.")

if os.path.exists("new_name.txt"):
    os.remove("new_name.txt")  # remove the old file first so that no error occurs
os.rename("old_name.txt", "new_name.txt")
print("File renamed from old_name.txt to new_name.txt")
