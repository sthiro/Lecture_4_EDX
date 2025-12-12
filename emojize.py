import emoji


def main():
    input_text = input("Input: ")
    print("Output:", emoji.emojize(input_text, language="alias"))


main()
