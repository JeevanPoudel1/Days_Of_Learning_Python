
import random


def random_num(max_num):
    """Generate a random integer between 1 and max_num."""
    return random.randint(1, max_num)


def get_valid_number():
    """Get a valid positive integer from the user."""
    while True:
        try:
            number = int(input("Enter a number: "))

            if number < 1:
                print("Please enter a number greater than or equal to 1.")
                continue

            return number

        except ValueError:
            print("Please enter a valid number.")


def guessing_game():
    print("===== NUMBER GUESSING GAME =====")

    max_num = get_valid_number()
    random_number = random_num(max_num)

    while True:
        guess = get_valid_number()

        if guess == random_number:
            print("Congratulations! You guessed it right!")
            break

        elif guess < random_number:
            print("Your guess is too low. Try again!")

        else:
            print("Your guess is too high. Try again!")

        continue_guessing = input(
            "Do you want to continue guessing? (yes/no): "
        ).strip().lower()

        if continue_guessing != "yes":
            print(f"The correct number was {random_number}.")
            print("Thank you for playing!")
            break


guessing_game()
