# Diya Gawande
# 1/24/2025

# Function to encrypt the plaintext using the Caesar cipher
def encrypt(plaintext, key):
    ciphertext = ""
    for char in plaintext:
        if char.isalpha():
            shift = key % 26
            if char.islower():
                ciphertext += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
            elif char.isupper():
                ciphertext += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        else:
            ciphertext += char
    return ciphertext

# Function to decrypt the ciphertext using the Caesar cipher
def decrypt(ciphertext, key):
    plaintext = ""
    for char in ciphertext:
        if char.isalpha():
            shift = key % 26
            if char.islower():
                plaintext += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
            elif char.isupper():
                plaintext += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
        else:
            plaintext += char
    return plaintext

# Prompt user to select "Encrypt (E)" or "Decrypt (D)"
choice = input("Select 'Encrypt (E)' or 'Decrypt (D)': ").upper()

# Prompt user to enter message to encrypt/decrypt
message = input("Enter message to encrypt/decrypt: ")

# Prompt user to enter key
key = int(input("Enter key: "))

# Perform encryption or decryption based on user choice
if choice == 'E':
    result = encrypt(message, key)
    print("Encrypted text: " + result)
elif choice == 'D':
    result = decrypt(message, key)
    print("Decrypted text: " + result)
else:
    print("Invalid choice. Please select 'E' for encryption or 'D' for decryption.")
