my_set = {1, 2, 3, "apple", "banana", False}
print(my_set)

dup_list = [1, 3, 5, 4, 4, 6, 3, 1, 1]
another_set = set(dup_list)
print(another_set)

my_set.add("orange")
print(my_set)

my_set.remove(False)
print(my_set)

my_set.discard("apple")
print(my_set)

# Union
set1 = {1, 2, 3}
set2 = {3, 4, 5}

# union_set = set1.union(set2)
union_set = set1 | set2
print(union_set)

# Intersection
# intersection_set = set1.intersection(set2)
intersection_set = set1 & set2
print(intersection_set)

# Difference
# difference_set = set1.difference(set2)
difference_set = set1 - set2
print(difference_set)

box1 = {'car', 'ball', 'doll', 'robot'}
box2 = {'doll', 'robot', 'train'}
unique_to_box1 = box1 - box2
print(unique_to_box1)