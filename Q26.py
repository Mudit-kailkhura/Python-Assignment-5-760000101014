# Q26. Write a program to demonstrate opening a file in append and read mode (a+).
with open("aplus.txt", "w") as f:
    f.write("Existing content.\n")

f = open("aplus.txt", "a+") 
f.write("New line added using a+.\n")
f.seek(0)
print(f.read())
f.close()
