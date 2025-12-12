# Use inflect library and use below function
# p.join(('apples', 'bananas', 'carrots'), conj='and even')

import inflect
p = inflect.engine()
name_list = []

while True:
    try:
        names_input = input("Name: ")
        name_list.append(names_input)

    except EOFError:

        English = p.join(name_list, conj='and') #Using the inflect library
        print("\nAdieu,", "adieu, to",English)
        break
















