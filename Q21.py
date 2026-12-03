# Q21. Write a program to demonstrate opening a file in read mode (r).
with open("sample.txt", "w") as f:
    f.write("Hello from sample file.\n")

f = open("sample.txt", "r")  
print(f.read())
f.close()
