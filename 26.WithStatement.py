with open('example.txt', 'r') as file:
    contents = file.read()
    print(contents)

with open('example.txt', 'w') as file:
    file.write('Hello, Python')