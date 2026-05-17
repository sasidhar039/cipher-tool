# ── Caesar Cipher ──────────────────────────────────────────
def caesar_encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def caesar_decrypt(text, shift):
    return caesar_encrypt(text, -shift)

# ── Vigenere Cipher ────────────────────────────────────────
def vigenere_encrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
            key_index += 1
        else:
            result += char
    return result

def vigenere_decrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0
    for char in text:
        if char.isalpha():
            shift = ord(key[key_index % len(key)]) - ord('A')
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base - shift) % 26 + base)
            key_index += 1
        else:
            result += char
    return result

# ── XOR Cipher ─────────────────────────────────────────────
def xor_encrypt(text, key):
    return ''.join(chr(ord(char) ^ key) for char in text)

def xor_decrypt(text, key):
    return xor_encrypt(text, key)

# ── Brute Force Caesar Crack ───────────────────────────────
def brute_force_caesar(text):
    print("\n--- Brute Force Results ---")
    for shift in range(1, 26):
        print(f"Shift {shift:2d}: {caesar_decrypt(text, shift)}")

# ── File Encryption ────────────────────────────────────────
def encrypt_file(filename, shift):
    try:
        with open(filename, 'r') as f:
            content = f.read()
        encrypted = caesar_encrypt(content, shift)
        with open(filename + ".enc", 'w') as f:
            f.write(encrypted)
        print(f"File encrypted and saved as {filename}.enc")
    except FileNotFoundError:
        print("File not found. Check the filename.")

def decrypt_file(filename, shift):
    try:
        with open(filename, 'r') as f:
            content = f.read()
        decrypted = caesar_decrypt(content, shift)
        with open(filename.replace(".enc", "_decrypted.txt"), 'w') as f:
            f.write(decrypted)
        print("File decrypted successfully.")
    except FileNotFoundError:
        print("File not found. Check the filename.")

# ── Main Menu ──────────────────────────────────────────────
def main():
    while True:
        print("\n=== Cipher Tool ===")
        print("1. Caesar Cipher")
        print("2. Vigenere Cipher")
        print("3. XOR Cipher")
        print("4. Brute Force Crack Caesar")
        print("5. Encrypt a File")
        print("6. Decrypt a File")
        print("7. Exit")
        choice = input("Choose (1-7): ")

        if choice == '1':
            text = input("Enter text: ")
            shift = int(input("Enter shift key (number): "))
            action = input("Encrypt or Decrypt? (e/d): ")
            if action == 'e':
                print("Encrypted:", caesar_encrypt(text, shift))
            else:
                print("Decrypted:", caesar_decrypt(text, shift))

        elif choice == '2':
            text = input("Enter text: ")
            key = input("Enter keyword: ")
            action = input("Encrypt or Decrypt? (e/d): ")
            if action == 'e':
                print("Encrypted:", vigenere_encrypt(text, key))
            else:
                print("Decrypted:", vigenere_decrypt(text, key))

        elif choice == '3':
            text = input("Enter text: ")
            key = int(input("Enter key (number 1-255): "))
            action = input("Encrypt or Decrypt? (e/d): ")
            if action == 'e':
                print("Encrypted:", xor_encrypt(text, key))
            else:
                print("Decrypted:", xor_decrypt(text, key))

        elif choice == '4':
            text = input("Enter encrypted text to crack: ")
            brute_force_caesar(text)

        elif choice == '5':
            filename = input("Enter filename to encrypt (e.g. notes.txt): ")
            shift = int(input("Enter shift key: "))
            encrypt_file(filename, shift)

        elif choice == '6':
            filename = input("Enter filename to decrypt (e.g. notes.txt.enc): ")
            shift = int(input("Enter shift key: "))
            decrypt_file(filename, shift)

        elif choice == '7':
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1 to 7.")

if __name__ == "__main__":
    main()