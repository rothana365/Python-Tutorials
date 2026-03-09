try:
    result = 10 / 2
    print(result)
except ZeroDivisionError:
    print("Oops! You cannot divide by zero!")

print("Program continues")

try:
    user_input = int(input("Enter a number: "))
    result = 10 / user_input
except ValueError:
    print("Thats one a number. Please enter a valid number")
except ZeroDivisionError:
    print("Can't divide by zero!")

try:
    age = int(input("Enter an age: "))
except ValueError:
    print("Invalid age. Please enter a number")
else:
    if age >= 18:
        print("You are an adult!")
    else:
        print("You are a minor")

