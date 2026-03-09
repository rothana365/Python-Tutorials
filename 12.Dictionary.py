my_dict = {"name": "Rothana", "age": 60, "city": "PP"}
print(type(my_dict))
print(my_dict["name"])
# print(my_dict["country"]) error

print(my_dict.get("city", "Not found"))

my_dict["age"] = 70
print(my_dict)

my_dict["country"] = "India"
print(my_dict)

popped_value = my_dict.pop("city")
print(my_dict)
print(popped_value)

del my_dict["age"]
print(my_dict)

for key, value in my_dict.items():
    print(f"{key}: {value}")

print("name" in my_dict)