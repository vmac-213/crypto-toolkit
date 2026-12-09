#keyword letter pairs* mouse we love math mo usem mous we love math mw oe .. keyword = column plaintext = row
alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
keyword = input("Enter the keyword: ").upper()
plaintext = input("Enter the plaintext: ").upper()
cipher = ''

print("COLUMN")
for i in range(len(keyword)):
    print(keyword[i] + " " + str(alphabet.index(keyword[i])))

print("ROW")
for i in range(len(plaintext)):
    print(plaintext[i] + " " + str(alphabet.index(plaintext[i])))

for i in range(len(plaintext)):
    fullindex = alphabet.index(plaintext[i]) + alphabet.index(keyword[i % len(keyword)])
    cipher += alphabet[fullindex % 26]
print("CIPHERTEXT: " + cipher)
