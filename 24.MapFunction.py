numbers = [1, 2, 3, 4, 5]
result = []
for i in numbers:
    result.append(i * 2)
print(result)

doubled = map(lambda x: x * 2, numbers)
print(list(doubled))

fruits = ["apple", "banana", "cherry"]
uppercase_fruits = map(str.upper, fruits)
print(list(uppercase_fruits))