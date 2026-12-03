# Q36. Write a program to find the longest word in a text file.
with open("sample.txt", "w") as f:
    f.write("Python is an extraordinary programming language.\nIt is easy.\n")

with open("sample.txt", "r") as f:
    words = f.read().split()
longest = ""
for w in words:
    w = w.strip(".,!?;:")
    if len(w) > len(longest):
        longest = w
print("Longest word:", longest)
