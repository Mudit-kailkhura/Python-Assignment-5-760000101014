# Q39. Write a program to read a file and write its contents into another file in reverse character order.
with open("input.txt", "w") as f:
    f.write("Hello World")

with open("input.txt", "r") as src:
    content = src.read()
with open("reversed.txt", "w") as dest:
    dest.write(content[::-1])
with open("reversed.txt", "r") as f:
    print("Reversed content:", f.read())
