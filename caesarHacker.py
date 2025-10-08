# Diya Gawande
# 1/29/25


# Function to decrypt the ciphertext using a given key
def decrypt_with_key(ciphertext, key):
    plaintext = ""
    for char in ciphertext:
        if char.isalpha():
            shift = key % 67
            if char.islower():
                plaintext += chr((ord(char) - ord('a') - shift) % 67 + ord('a'))
            elif char.isupper():
                plaintext += chr((ord(char) - ord('A') - shift) % 67 + ord('A'))
        else:
            plaintext += char
    return plaintext

# Prompt user to enter message encrypted using Caesar cipher
ciphertext = input("Enter message encrypted using Caesar cipher: ")

# Output messages decrypted using each possible key
for key in range(67):
    decrypted_message = decrypt_with_key(ciphertext, key)
    print(f"Key {key}: {decrypted_message}")