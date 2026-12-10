#keyword letter pairs* mouse we love math mo usem mous we love math mw oe .. keyword = column plaintext = row
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']


def vigenereencrypt(plaintext, keyword):
    cipher = ''
    for i in range(len(plaintext)):
        if plaintext.upper()[i] not in alphabet:
            cipher += plaintext[i]
        else:
            fullindex = alphabet.index(plaintext.upper()[i]) + alphabet.index(keyword.upper()[i % len(keyword)])
            cipher += alphabet[fullindex % 26]
    return cipher


def vigeneredecrypt(cipher, keyword):
    decipher = ''
    for i in range(len(cipher)):
        if cipher.upper()[i] not in alphabet:
            decipher += cipher[i]
        else:
            decrypt_dex = alphabet.index(cipher.upper()[i]) - alphabet.index(keyword.upper()[i % len(keyword)])
            decipher += alphabet[decrypt_dex % 26]
    return decipher

if __name__ == "__main__":
    keyword = input("Enter the keyword: ")
    if keyword.isalpha() == False or len(keyword) == 0:
        print("Keyword must contain only letters and cannot be empty.")
    else:
        plaintext = input("Enter the plaintext: ")
        print(vigenereencrypt(plaintext, keyword))
        print(vigeneredecrypt(vigenereencrypt(plaintext, keyword), keyword))

