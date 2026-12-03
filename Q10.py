# Q10. Write a program to display the contents of a file in reverse order of lines.
with open("sample.txt", "w") as f:
    f.write("Line 1: Python\nLine 2: Java\nLine 3: C++\nLine 4: JavaScript\n")

with open("sample.txt", "r") as f:
    lines = f.readlines()
for line in reversed(lines):
    print(line.strip())
