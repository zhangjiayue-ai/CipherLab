def main():
    print("\n"
          "Welcome to CipherLab!\n"
          "\n"
          "a) CAESAR CIPHER\n"
          "i. Encrypt a message\n"
          "ii. Decrypt a message\n"
          "iii. Carry out a brute force attack\n"
          "\n"
          "b) AFFINE CIPHER\n"
          "i. Encrypt a message\n"
          "ii. Decrypt a message\n"
          "iii. Carry out a brute force attack\n"
          "\n"
          "c) Exit\n"
        )
    while True:
        purpose = input("Your purpose? ").strip().lower()
        if purpose == "ai":
            message = input("Enter your message: ")
            while True:
                try:
                    key = int(input("Enter your key: "))
                    result = c_encrypt(message, key)
                    print(result)
                    break
                except ValueError:
                    print("Key must be an integer from 0 to 25")

        elif purpose == "aii":
            message = input("Enter your message: ")
            while True:
                try:
                    key = int(input("Enter your key: "))
                    result = c_decrypt(message, key)
                    print(result)
                    break
                except ValueError:
                    print("Key must be an integer from 0 to 25")

        elif purpose == "aiii":
            message = input("Enter your message: ")
            result = c_brute_force_attack(message)
            for key, decrypted in result.items():
                print(f"Key {key:02}: {decrypted}")

        elif purpose == "bi":
            message = input("Enter your message: ")
            while True:
                try:
                    a = int(input("Enter a: "))
                    if a not in (1,3,5,7,9,11,15,17,19,21,23,25):
                        raise ValueError
                    break
                except ValueError:
                    print("a must be an integer from 0 to 25 co-prime to 26")
            while True:
                try:
                    b = int(input("Enter b: "))
                    result = a_encrypt(message, a, b)
                    print(result)
                    break
                except ValueError:
                    print("b must be an integer from 0 to 25")

        elif purpose == "bii":
            message = input("Enter your message: ")
            while True:
                try:
                    a = int(input("Enter a: "))
                    if a not in (1,3,5,7,9,11,15,17,19,21,23,25):
                        raise ValueError
                    break
                except ValueError:
                    print("a must be an integer from 0 to 25 co-prime to 26")
            while True:
                try:
                    b = int(input("Enter b: "))
                    result = a_decrypt(message, a, b)
                    print(result)
                    break
                except ValueError:
                    print("b must be an integer from 0 to 25")

        elif purpose == "biii":
            message = input("Enter your message: ")
            result = a_brute_force_attack(message)
            for (a, b), decrypted in result.items():
                print(f"a = {a:02}, b = {b:02}: {decrypted}")

        elif purpose == "c":
            print("Goodbye!")
            break

        else:
            print("Try again")
            continue

def c_encrypt(message, key):
    if not isinstance(key, int) or key < 0 or key > 25:
        raise ValueError("Key must be an integer from 0 to 25")
    lower_alphabet = "abcdefghijklmnopqrstuvwxyz"
    upper_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    for char in message:
        if char in lower_alphabet:
            new = (lower_alphabet.index(char) + int(key)) % 26
            result += lower_alphabet[new]
        elif char in upper_alphabet:
            new = (upper_alphabet.index(char) + int(key)) % 26
            result += upper_alphabet[new]
        else:
            result += char
    return result

def c_decrypt(message, key):
    if not isinstance(key, int) or key < 0 or key > 25:
        raise ValueError("Key must be an integer from 0 to 25")
    lower_alphabet = "abcdefghijklmnopqrstuvwxyz"
    upper_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    for char in message:
        if char in lower_alphabet:
            new = (lower_alphabet.index(char) - int(key)) % 26
            result += lower_alphabet[new]
        elif char in upper_alphabet:
            new = (upper_alphabet.index(char) - int(key)) % 26
            result += upper_alphabet[new]
        else:
            result += char
    return result

def c_brute_force_attack(message):
    lower_alphabet = "abcdefghijklmnopqrstuvwxyz"
    upper_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    results = {}
    for key in range(26):
        decrypted = ""
        for char in message:
            if char in lower_alphabet:
                new = (lower_alphabet.index(char) - key) % 26
                decrypted += lower_alphabet[new]
            elif char in upper_alphabet:
                new = (upper_alphabet.index(char) - key) % 26
                decrypted += upper_alphabet[new]
            else:
                decrypted += char
        results[key] = decrypted
    return results

def a_encrypt(message, a, b):
    if not isinstance(a, int) or a not in (1,3,5,7,9,11,15,17,19,21,23,25):
        raise ValueError("a must be an integer from 0 to 25 co-prime to 26")
    if not isinstance(b, int) or b < 0 or b > 25:
        raise ValueError("b must be an integer from 0 to 25")
    lower_alphabet = "abcdefghijklmnopqrstuvwxyz"
    upper_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    for char in message:
        if char in lower_alphabet:
            new = (a*int(lower_alphabet.index(char))+b) % 26
            result += lower_alphabet[new]
        elif char in upper_alphabet:
            new = (a*int(upper_alphabet.index(char))+b) % 26
            result += upper_alphabet[new]
        else:
            result += char
    return result

def a_decrypt(message, a, b):
    if not isinstance(a, int) or a not in (1,3,5,7,9,11,15,17,19,21,23,25):
        raise ValueError("a must be an integer from 0 to 25 co-prime to 26")
    if not isinstance(b, int) or b < 0 or b > 25:
        raise ValueError("b must be an integer from 0 to 25")
    lower_alphabet = "abcdefghijklmnopqrstuvwxyz"
    upper_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    result = ""
    inverse = pow(a, -1, 26)
    for char in message:
        if char in lower_alphabet:
            new = (inverse*(int(lower_alphabet.index(char))-b)) % 26
            result += lower_alphabet[new]
        elif char in upper_alphabet:
            new = (inverse*(int(upper_alphabet.index(char))-b)) % 26
            result += upper_alphabet[new]
        else:
            result += char
    return result

def a_brute_force_attack(message):
    results = {}
    a = (1,3,5,7,9,11,15,17,19,21,23,25)
    for a in a:
        for b in range(26):
            decrypted = a_decrypt(message, a, b)
            results[(a,b)] = decrypted
    return results

if __name__ == "__main__":
    main()
