#keyword letter pairs* mouse we love math mo usem mous we love math mw oe .. keyword = column plaintext = row
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

if __name__ == "__main__":
    keyword = input("Enter the keyword: ")
    plaintext = input("Enter the plaintext: ")

def vigenereencrypt(plaintext, keyword):
    cipher = ''
    for i in range(len(plaintext)):
        fullindex = alphabet.index(plaintext.upper()[i]) + alphabet.index(keyword.upper()[i % len(keyword)])
        cipher += alphabet[fullindex % 26]
    return cipher

print(vigenereencrypt(plaintext, keyword))
