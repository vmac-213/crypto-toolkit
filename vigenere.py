#keyword letter pairs* mouse we love math mo usem mous we love math mw oe .. keyword = column plaintext = row
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

def vigenereencrypt(plaintext, keyword):
    cipher = ''
    key_pos = 0
    for i in range(len(plaintext)):
        if plaintext.upper()[i] not in alphabet:
            cipher += plaintext[i]
        else:
            case = plaintext[i].isupper()
            fullindex = alphabet.index(plaintext.upper()[i]) + alphabet.index(keyword.upper()[key_pos % len(keyword)])
            key_pos += 1
            if case:
                cipher += alphabet[fullindex % 26]
            else:
                cipher += alphabet[fullindex % 26].lower()
    return cipher


def vigeneredecrypt(cipher, keyword):
    decipher = ''
    key_pos = 0
    for i in range(len(cipher)):
        if cipher.upper()[i] not in alphabet:
            decipher += cipher[i]
        else:
            case = cipher[i].isupper()
            decrypt_dex = alphabet.index(cipher.upper()[i]) - alphabet.index(keyword.upper()[key_pos % len(keyword)])
            key_pos += 1
            if case:
                decipher += alphabet[decrypt_dex % 26]
            else:
                decipher += alphabet[decrypt_dex % 26].lower()
    return decipher

if __name__ == "__main__":
    keyword = input("Enter the keyword: ")
    if keyword.isalpha() == False:
        print("Keyword must contain only letters and cannot be empty.")
    else:
        plaintext = input("Enter the plaintext: ")
        print(vigenereencrypt(plaintext, keyword))
        print(vigeneredecrypt(vigenereencrypt(plaintext, keyword), keyword))

