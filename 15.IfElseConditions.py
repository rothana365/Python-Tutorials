age = 18
if age < 18:
    print("You are a minor")
elif age == 18:
    print("You just became an adult")
else:
    print("You are an adult")

number = 10
if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("The number is zero")

score = 87
if score >= 40:
    if score >= 90:
        print("Grade A")
    elif score >= 75:
        print("Grade B")
    elif score >= 60:
        print("Grade C")
    else:
        print("Grade D")
else:
    print("Failed")