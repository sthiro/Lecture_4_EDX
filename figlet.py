import sys
from pyfiglet import Figlet
import random as rd

figlet = Figlet()
figlet_font = figlet.getFonts() # Gets all the font in list format

def main():
    random_font()
    user_input_list = sys.argv[1:] # Gets the value after the file name and make it as string 
    user_input_str = " ".join(user_input_list)
    print(user_input_str)
    print(figlet.renderText(user_input_str)) # nephew


def random_font():
    random_font = rd.choice(figlet_font) #Chooses random font
    print(f"random font choice '{random_font}'")
    figlet.setFont(font=random_font) #delta_corps_priest_1

def selected_font(selected_font):
    print(f"selected font choice '{selected_font}'")
    figlet.setFont(font=selected_font) #delta_corps_priest_

main()