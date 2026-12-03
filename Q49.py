# Q49. Write a program to rename a text file and then display its contents.
import os
with open("first_name.txt", "w") as f:
    f.write("Content of the renamed file.")

if os.path.exists("second_name.txt"):
    os.remove("second_name.txt")
os.rename("first_name.txt", "second_name.txt")
print("File renamed to second_name.txt")
with open("second_name.txt", "r") as f:
    print("Contents:", f.read())
