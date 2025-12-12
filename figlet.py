import sys
from pyfiglet import Figlet
from pyfiglet import FontNotFound #For the use of error detecting in try and except
import random as rd

figlet = Figlet()
figlet_font = figlet.getFonts()  # Gets all the font in list format


def main():    
    
    try:
        
        if len(sys.argv) > 1: #if there is argument (note first element is file name)
            
            if  sys.argv[1] in ["-f","--font"]: #Checks whether input first element contain any arguments
                font = sys.argv[2]
                selected_font(font)
            else:
                raise ValueError

        else: #If there is no arg
            random_font()
            
        user_input = input("Input: ")
        print("Output:")
        print(figlet.renderText(user_input))
        
    except (FontNotFound, ValueError, IndexError) as e:

        sys.exit("Invalid usage")
        

def random_font():

    random_font = rd.choice(figlet_font)  # Chooses random font
    figlet.setFont(font=random_font)  # delta_corps_priest_1
 


def selected_font(selected_font):
    
    figlet.setFont(font=selected_font)  


main()
