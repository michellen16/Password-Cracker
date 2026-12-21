import hashlib
import time

'''User hashes:'''
userOne = "dc192597ef595af91d2902d16061a80003e841360bcfd17cbb8c89f55a839b78fc5c02e9293f1734c69738767d4abc4c384cdec2acfc14e0aabf0a83170d3087"
userTwo = "683b5de5a4d1c179d4c6d1a4eff3d4550f152c9758f5869a80328a68a17ee0bc"
userThree = "db9f1cb2672456e9fdb6ab6a059a1736af3cc0a44abe33886c0b510fc5577b6265742b6b26b16d30936930a9d68f3bc925d04e7e1e19a44c1e17febd35cd9825"
userFour = "3aa61a57d75a16ac6e07cd59434ed4d42871981bdd65b593a2053749819f0c6515975e2eba99bec6a3b5f725270b353b"
userFive = "f0642aced7311c499ee0c41a69e7bc5a1de531e2"
userSix = "fca39f8bde81ea410c06b6b1c1eb4c3bf0abe9e4e0f781be0e9adc80"
userSeven = "0815f26d4728cb35da3dd1254879fb3b0bdd80934449c8de79ac916f46c02370"

'''
userOne hash length: 128
userTwo hash length: 64
userThree hash length: 128
userFour hash length: 96
userFive hash length: 40
userSix hash length: 56
userSeven hash length: 64
'''

'''Common leet transformations:'''
leet = (('a', '4'), ('e', '3'), ('i', '1'), ('l', '1'), ('o', '0'), ('b', '8'), ('s', '5'), ('t', '7'), ('z', '2'))

'''User 7 substitution cipher map:'''
substitution = (('a', 't'), ('b', 'i'), ('c', 's'), ('d', 'b'), ('e', 'y'), ('f', 'z'), ('g', 'g'), ('h', 'u'), ('i', 'd'), ('j', 'k'), ('k', 'f'), ('l', 'e'), ('m', 'l'), ('n', 'm'), ('o', 'a'), ('p', 'x'), ('q', 'o'), ('r', 'h'), ('s', 'n'), ('t', 'v'), ('u', 'j'), ('v', 'w'), ('w', 'q'), ('x', 'p'), ('y', 'r'), ('z', 'c'))
subMap = dict(substitution)

'''Track execution time for each user:'''
startTime = time.time()

with open("dictionary.txt", "r") as file:

    for line in file:
        line = line.strip()

        '''Hash algorithm methods based on bit size:'''
        hashOne = hashlib.sha512(line.encode()).hexdigest()
        hashTwo = hashlib.blake2s(line.encode()).hexdigest()

        '''
        hashFour = hashlib.sha384(line.encode()).hexdigest()
        hashFive = hashlib.sha1(line.encode()).hexdigest()
        '''

        hashSix = hashlib.sha224(line.encode()).hexdigest()

        '''Checking which users uses the hash algorithm:'''
        if hashOne == userOne:
            userOneTime = time.time() - startTime
            print("user1:" + line + " - " + str(userOneTime))

        if hashTwo == userTwo:
            userTwoTime = time.time() - startTime
            print("user2:" + line + " - " + str(userTwoTime))

        '''
        if hashFour == userFour:
            print("user4:" + line)

        if hashFive == userFive:
            print("user5:" + line)
        '''

        if hashSix == userSix:
            userSixTime = time.time() - startTime
            print("user6:" + line + " - " + str(userSixTime))

        '''Users 1, 2, and 6 use it. Leaves users 4 and 5.'''

        '''Finding which user is hashed with a SALT:'''
        for i in range(100000):
            addSalt = line + f"{i:05}"

            '''hashFour = hashlib.sha384(addSalt.encode()).hexdigest()'''
            hashFive = hashlib.sha1(addSalt.encode()).hexdigest()

            '''
            if hashFour == userFour:
                print("user4:" + line)
                break
            '''

            if hashFive == userFive:
                userFiveTime = time.time() - startTime
                print("user5:" + line + " - " + str(userFiveTime))

                break

        '''User 5 is hashed with a SALT. Leaving only 4.'''

        '''User 4 uses leet, transforms all passwords to leet:'''
        leetLine = line

        for oldLeet, newLeet in leet:
            leetLine = leetLine.replace(oldLeet, newLeet)
            hashFour = hashlib.sha384(leetLine.encode()).hexdigest()

            if hashFour == userFour:
                userFourTime = time.time() - startTime
                print("user4:" + line + " - " + str(userFourTime))

                break

        '''Lastly, leaves user 3 with the caesar cipher shift:'''
        for shift in range(26):
            caesarLine = ""

            for char in line:
                num = ord(char)

                if 97 <= num <= 122:
                    caesarLine += chr((num - 97 + shift) % 26 + 97)
                elif 48 <= num <= 57:
                    caesarLine += chr((num - 48 + shift) % 10 + 48)

            hashThree = hashlib.sha3_512(caesarLine.encode()).hexdigest()

            if hashThree == userThree:
                userThreeTime = time.time() - startTime
                print("user3:" + line + " - " + str(userThreeTime))

                break

        '''User 7 substitution cipher and mapping:'''
        subLine = ""

        for char in line:
            subLine += subMap.get(char, char)

        hashSeven = hashlib.sha3_256(subLine.encode()).hexdigest()

        if hashSeven == userSeven:
            userSevenTime = time.time() - startTime
            print("user7:" + line + " - " + str(userSevenTime))

            break
