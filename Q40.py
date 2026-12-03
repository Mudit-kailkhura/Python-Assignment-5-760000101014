# Q40. Write a program to merge the contents of two text files into a third file.
with open("file1.txt", "w") as f:
    f.write("This is the first file.\n")
with open("file2.txt", "w") as f:
    f.write("This is the second file.\n")

with open("file1.txt", "r") as f1:
    data1 = f1.read()
with open("file2.txt", "r") as f2:
    data2 = f2.read()
with open("merged.txt", "w") as f3:
    f3.write(data1)
    f3.write(data2)
with open("merged.txt", "r") as f:
    print("Merged content:")
    print(f.read())
