import random


def random_num(max_num):
    """Generate a random integer from 1 to max_num (inclusive)."""
    return random.randint(1, max_num)


while True:
    try:
        input_data = int(input("Enter a number: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if input_data < 1:
        print("Please enter a number greater than or equal to 1.")
        continue

    # print(random_num(input_data))
    break


random_number = random_num(input_data)
if input_data == random_number:
    print("You guessed it right!")
else:
    if input_data < random_number:
        print(f"Your guess is too low. Retry!")
    else:
        print(f"Your guess is too high. Retry!")

    continue_guessing = input("Do you want to continue guessing? (yes/no): ").strip().lower()
    if continue_guessing == "yes":
        while True:
            try:
                input_data = int(input("Enter a number: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            if input_data < 1:
                print("Please enter a number greater than or equal to 1.")
                continue

            if input_data == random_number:
                print("You guessed it right!")
                break
            else:
                if input_data < random_number:
                    print(f"Your guess is too low. Retry!")
                else:
                    print(f"Your guess is too high. Retry!")

    else:
        print("Thank you for playing!")