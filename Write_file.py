with open("example.txt", "w", encoding="utf-8") as file:
    file.write("Hello, world!\n")
    file.write("I am learning file handling in Python.\n")

print("Text written to example.txt")

with open("example.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content, end="")
