alphabet = "abcdefghijklmnopqrstuvwxyz"

with open("encrypted.txt", "r") as file:
    cipherText = file.read()

'''Shifting each character in the cipher text:'''
for shift in range(26):
    decoded = ""

    for char in cipherText:
        num = ord(char)

        if 97 <= num <= 122:
            decoded += chr((num - 97 + shift) % 26 + 97)
        else:
            decoded += char

    print("Shift " + str(shift) + ": " + decoded)

'''Cipher substitution: '''
cipherSub = (('a', 't'), ('b', 'i'), ('c', 's'), ('d', 'b'), ('e', 'y'), ('f', 'z'), ('g', 'g'), ('h', 'u'), ('i', 'd'), ('j', 'k'), ('k', 'f'), ('l', 'e'), ('m', 'l'), ('n', 'm'), ('o', 'a'), ('p', 'x'), ('q', 'o'), ('r', 'h'), ('s', 'n'), ('t', 'v'), ('u', 'j'), ('v', 'w'), ('w', 'q'), ('x', 'p'), ('y', 'r'), ('z', 'c'))
mapping = dict(cipherSub)
reverseMap = {v: k for k, v in mapping.items()}

plainText = ""

'''Decoding the cipher text to plain text:'''
for char in cipherText:
    plainText += reverseMap.get(char, char)

print()
print("Plain text: " + plainText)
