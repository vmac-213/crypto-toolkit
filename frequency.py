#counter
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
alphadict = {letter: 0 for letter in alphabet}
text = input("Enter the text: ")

for i in range(len(text)):
    letter = text.upper()[i] 
    if letter in alphadict:
        alphadict[letter] += 1
print(alphadict)