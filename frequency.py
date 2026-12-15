#counter
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

def count_letters(text):
    alphadict = {letter: 0 for letter in alphabet}
    for i in range(len(text)):
        letter = text.upper()[i]
        if letter in alphadict:
            alphadict[letter] += 1
    return alphadict

if __name__ == "__main__":
    text = input("Enter the text: ")
    print(count_letters(text))