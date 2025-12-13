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

    level = get_level()
    
    generate_question(level)

    print(f"level {level}")

def get_level():

    level = "" 
    while not(level.isdecimal() and  0 < int(level) <= 3): #Runs if 
        level = input("Level: ")
        
    return int(level)


def generate_integer(level):

    rand_val = random.randint(0, level) #generate between 0, level inclusively
    return rand_val


def question_str(): #Gives in format "x + y"
 ...

def generate_question(): # generate 10 questions and answer , in dict format
    question_str()

if __name__ == "__main__":
    main()


