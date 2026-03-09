my_list = [1, 2, 3, "apple", "banana", True]
print(my_list)

my_list.append("cherry")
print(my_list)

my_list.extend([4, 5])
print(my_list)

my_list.insert(3, "grade")
print(my_list)
my_list.remove("banana")
print(my_list)

popped_element = my_list.pop(3)
print(my_list)
print(popped_element)

del my_list[1]
print(my_list)

my_list[2] = "orange"
print(my_list)

# Basic List operations
print(my_list[-1])

sub_list = my_list[2:5]
print(sub_list)

print(len(my_list))
print(len(sub_list))

print("orange" in my_list)