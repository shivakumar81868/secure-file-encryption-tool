import base64
import hashlib
import os

def encrypt_file(filename):
    with open(filename, 'rb') as file:
        data = file.read()

    encrypted_data = base64.b64encode(data)

    with open("encrypted_" + filename, 'wb') as file:
        file.write(encrypted_data)

    print("File encrypted successfully.")

def decrypt_file(filename):
    with open(filename, 'rb') as file:
        data = file.read()

    decrypted_data = base64.b64decode(data)

    with open("decrypted_" + filename.replace("encrypted_", ""), 'wb') as file:
        file.write(decrypted_data)

    print("File decrypted successfully.")

def generate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, 'rb') as file:
        for block in iter(lambda: file.read(4096), b""):
            sha256.update(block)

    return sha256.hexdigest()

def main():
    print("\n=== Secure File Encryption & Integrity Tool ===")
    print("1. Encrypt File")
    print("2. Decrypt File")
    print("3. Generate File Hash")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        filename = input("Enter file name to encrypt: ")
        if os.path.exists(filename):
            encrypt_file(filename)
            print("File Hash:", generate_hash("encrypted_" + filename))
        else:
            print("File not found.")

    elif choice == "2":
        filename = input("Enter encrypted file name: ")
        if os.path.exists(filename):
            decrypt_file(filename)
        else:
            print("File not found.")

    elif choice == "3":
        filename = input("Enter file name: ")
        if os.path.exists(filename):
            print("File Hash:", generate_hash(filename))
        else:
            print("File not found.")

    elif choice == "4":
        print("Exiting program.")

    else:
        print("Invalid choice.")

if __name__ == "__main__":
    main()
