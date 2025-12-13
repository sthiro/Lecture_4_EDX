# Prompts the user for a level, 𝑛. If the user does not input 1, 2, or 3, the program should prompt again.
# Randomly generates ten (10) math problems formatted as X + Y = , wherein each of X and Y is a non-negative integer with 𝑛 digits. No need to support operations other than addition (+).

# My rough plan

# make the question and answer in a  (10 questions) [Dictionary Format]
# - {key: values}
# - key should be str(question) and int(values) should be answer
# - generate two random number, merge them into x + y format
# - key = f"{str(x)} + {str(x)}"
# - value = eval(key)

# Generating random value Example:
# level 1 : 1 , 4, 5
# level 2 : 10, 43, 54
# level 3 : 145, 134, 530

# Score is out of 10
# number of lifes is 3
# life resets for every qyestion


import random


def main():

    score = 0
    level = get_level()  # returns string value either 1 ,2 or 3
    Q_A_dict = generate_question(level)  # Contains 10 q and a

    for question in Q_A_dict.keys():
        real_ans = Q_A_dict[question]
        hearts = 3

        while hearts > 0:  # Runs only when hearts greater than 0
            usr_ans = input(question + " = ")  # String type input

            if usr_ans == str(real_ans):  # If correct answer
                score += 1
                break  # Breaks only the while loop

            else:  # If wrong answer
                print("EEE")
                hearts -= 1

        if hearts == 0:
            print(question, "=", real_ans)

    print(f"Score: {score}")


def get_level():

    level = ""
    while not (level.isdecimal() and 0 < int(level) <= 3 and level != ""):  # Runs if
        level = input("Level: ")

    return int(level)


def generate_integer(level):

    match level:
        case 1:
            rand_val = random.randint(0, 9)  # generate between 0, level inclusively

        case 2:
            rand_val = random.randint(10, 99)  # generate between 0, level inclusively

        case 3:
            rand_val = random.randint(100, 999)

    return rand_val


def question_str(level):  # Gives in format "x + y" string

    x = generate_integer(level)
    y = generate_integer(level)

    question = f"{str(x)} + {str(y)}"  # "x + y" str format
    answer = eval(question)  # Gets int value for this question

    return question, answer  # Note question is str, answer is int


def generate_question(level):  # generate 10 questions and answer , in dict format

    question_dict = {}

    for _ in range(10):
        question, answer = question_str(level)  # Assigns returned value
        question_dict[question] = answer

    return question_dict
    # Returns dict where keys are str(Question) and int(answer)


if __name__ == "__main__":
    main()
