# Q38. Write a program to read a text file and convert all lowercase letters into uppercase letters in another file.
with open("input.txt", "w") as f:
    f.write("this is a lowercase text file.\nconvert it to uppercase.\n")

with open("input.txt", "r") as src:
    content = src.read()
with open("output_upper.txt", "w") as dest:
    dest.write(content.upper())
print("Converted content saved in output_upper.txt:")
with open("output_upper.txt", "r") as f:
    print(f.read())
