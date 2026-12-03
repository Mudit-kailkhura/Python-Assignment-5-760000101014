# Q34. Write a program to count the occurrences of a particular word in a text file.
with open("sample.txt", "w") as f:
    f.write("Python is easy to learn.\nPython is powerful.\nI love Python\n")

word = input("Enter the word to count: ")
with open("sample.txt", "r") as f:
    content = f.read().lower()
words = content.split()
count = 0
for w in words:
    if w.strip(".,!?;:") == word.lower():
        count += 1
print("Occurrences of", word, ":", count)
