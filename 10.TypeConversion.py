# Calculating someone's age from their birth year
from pyexpat.errors import messages

birth_year = int(input("Enter your birth year: "))
# birth_year = int(birth_year)
# print(type(birth_year))
current_year = 2026
age = current_year - birth_year
print('Your age is:', age)

# Calculate the price after tax
price = float(input("Enter the price of a product: "))
tax_race = 0.1
total_price = price + (price * tax_race)
print(total_price)

items = ("apple", "banana", "orange")
fruits_list = list(items)
fruits_list.append("cherry")
print(fruits_list)

mutable_list = ['Python', 'Django', 'React']
immutable_tuple = tuple(mutable_list)
print(immutable_tuple)

ages = 20
message = "You are " + str(ages) + " years old"
# print(message)

is_member = True
discount = 500 * int(is_member)
print("Your discount is:", discount)
print(int(is_member))