# Q15. Write a program to append additional text to an existing file.
with open("sample.txt", "w") as f:
    f.write("This is the first line.\n")

with open("sample.txt", "a") as f:
    f.write("This line is appended.\n")

with open("sample.txt", "r") as f:
    print(f.read())
