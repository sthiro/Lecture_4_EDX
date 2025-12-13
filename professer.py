#Prompts the user for a level, 𝑛. If the user does not input 1, 2, or 3, the program should prompt again.
#Randomly generates ten (10) math problems formatted as X + Y = , wherein each of X and Y is a non-negative integer with 𝑛 digits. No need to support operations other than addition (+).

# My plan

# make the question and answer in a  (10 questions)
# - {key: values}
# key should be str(question) and int(values) should be answer
# generate two random number, merge them into x + y format
# key = f"{str(x)} + {str(x)}"
# value = eval(key)

# Generating random value Example:
# level 1 : 1 , 4, 5
# level 2 : 10, 43, 54
# level 3 : 145, 134, 530

# Score is out of 10
# hearts is 3
# heart reset for each question and decreases by one for each incorrect question







import random

def main():
    get_level()


def get_level():
    level = "" #
    while level.isdecimal() and int(level):
        level = input("Level: ")


def generate_integer(level):
    ...


if __name__ == "__main__":
    main()


