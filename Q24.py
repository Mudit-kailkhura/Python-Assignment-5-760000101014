# Q24. Write a program to demonstrate opening a file in read and write mode (r+).
with open("rplus.txt", "w") as f:
    f.write("Original content.")

f = open("rplus.txt", "r+") 
print("Read:", f.read())
f.write(" Added using r+.")
f.seek(0)
print("After write:", f.read())
f.close()
