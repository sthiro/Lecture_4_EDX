# Prompts the user for a level, 𝑛. If the user does not input a positive integer, the program should prompt again.
# Randomly generates an integer between 1 and 𝑛, inclusive, using the random module.
# Prompts the user to guess that integer. If the guess is not a positive integer, the program should prompt the user again.
# If the guess is smaller than that integer, the program should output Too small! and prompt the user again.
# If the guess is larger than that integer, the program should output Too large! and prompt the user again.
# If the guess is the same as that integer, the program should output Just right! and exit.

import random as rd


def main():
    while True:
        try:
            level = int(input("Level: "))
            random_val = rd.randint(1, level)  # Inclusive , If there is negative input if it will raise error itself
            break
        except ValueError:
            continue

    while True:
        try:

            user_num = int(input("Guess: "))  # Input user Guess number
            error_detection(user_num)

            if user_num > random_val:
                print("Too large!")

            elif user_num < random_val:
                print("Too small!")

            else:  # User predicts the random generated number !
                print("Just right!")
                break

        except ValueError:
            continue


def error_detection(user_num):
    if user_num <= 0:  # if non positive (including zero)
        raise ValueError


main()
