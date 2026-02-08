def caesar_cipher(text, mode, shift):
    result = ""

    if mode == "decrypt":
        shift =-shift

    for char in text:
        if char.isupper():
            result += chr((ord(char) - 65 + shift) % 26 + 65)

        elif char.islower():
            result += chr((ord(char) - 97 + shift) % 26 + 97)

        else:
            result += char

    return result

print("Caesar Cipher Program")
message = input("Enter a message: ")
shift = int(input("Enter a shift value: "))
choice = input("Type 'ecrypt' or 'decrypt'").lower()

if choice in ['encrypt','decrypt']:
    output = caesar_cipher(message, choice, shift)
    print(f"\nResult: {output}")
else:
    print("Invalid choice. Please type again")