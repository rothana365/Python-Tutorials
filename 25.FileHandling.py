# Syntax
# file = open("filename", "mode")

file1 = open('example.txt', "r")
content = file1.read()
print(content)
file1.close()

file2 = open('example.txt', "w")
file2.write("This is a line written by program")
file2.close()

file3 = open('example.txt', "a")
file3.write("This text will be appended")
file3.close()

try:
    file4 = open('example-x.txt', "x")
    file4.write("This will only write if the file does not exist")
    file4.close()
except FileExistsError:
    print("File already exists!")

file5 = open("images.png", 'rb')
data = file5.read()
print(data)
file5.close()

file6 = open('example.txt', "r+")
content = file6.read()
print(content)
file6.write("\nAdding a new line")
file6.close()

file7 = open("example.txt", "w+")
file7.write("This will overwrite the existing content")
content = file7.read()
file7.seek(0)
contents = file7.read()
print(contents)
file7.close()

file8 = open("example.txt", "a+")
file8.write("\nAppending new content")
file8.seek(0)
contents = file8.read()
print(contents)
file8.close()