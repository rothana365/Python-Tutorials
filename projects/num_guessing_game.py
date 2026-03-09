import random

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    print("Computer: I have selected a number between 1 and 100. Try to guess it!")

    selected_number = random.randint(1, 100)
    print("Select number: ", selected_number)

    attempts = 0
    while True:
        try:
            guess = int(input("Enter your guess: "))
            # attempts = attempts + 1
            attempts += 1

            if guess < selected_number:
                print("Hint: Too low! Try again.")
            elif guess < selected_number:
                print("Hint: Too high! Try again.")
            else:
                print(f"Congrats! You guessed the right number in {attempts} attempts.")
                break
        except ValueError:
            print("Invalid input! Please enter a number")