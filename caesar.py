alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
shift = int(input("Enter the shift value: "))
message = input("Enter the message to encrypt: ")
def encrypt(message, shift):
    result = ''
    for i in range(len(message)):
        if message.upper()[i] not in alphabet:
            result += message[i]
        else:
            result += alphabet[(alphabet.index(message.upper()[i]) + shift) % 26]
    return result
print(encrypt(message, shift))

def decrypt(message, shift):
    result = ''
    for i in range(len(message)):
        if message.upper()[i] not in alphabet:
            result += message[i]
        else:
            result += alphabet[(alphabet.index(message.upper()[i]) - shift) % 26]
    return result
print(decrypt(encrypt(message, shift), shift))
