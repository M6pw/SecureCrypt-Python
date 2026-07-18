from cryptography.fernet import Fernet
import os


# Generate and save encryption key
def generate_key():
    key = Fernet.generate_key()

    with open("secret.key", "wb") as file:
        file.write(key)

    print("Encryption key created successfully!")


# Load encryption key
def load_key():
    with open("secret.key", "rb") as file:
        return file.read()


# Encrypt message
def encrypt_message(message):
    key = load_key()
    cipher = Fernet(key)

    encrypted_message = cipher.encrypt(message.encode())

    return encrypted_message.decode()


# Decrypt message
def decrypt_message(encrypted_message):
    key = load_key()
    cipher = Fernet(key)

    decrypted_message = cipher.decrypt(encrypted_message.encode())

    return decrypted_message.decode()


# Main program
def main():

    if not os.path.exists("secret.key"):
        generate_key()

    while True:
        print("\n===== SecureCrypt 🔐 =====")
        print("1. Encrypt Message")
        print("2. Decrypt Message")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            message = input("Enter message: ")

            encrypted = encrypt_message(message)

            print("\nEncrypted Message:")
            print(encrypted)


        elif choice == "2":
            encrypted_message = input("Enter encrypted message: ")

            try:
                decrypted = decrypt_message(encrypted_message)

                print("\nOriginal Message:")
                print(decrypted)

            except:
                print("Invalid encrypted message or wrong key!")


        elif choice == "3":
            print("Goodbye!")
            break


        else:
            print("Invalid choice!")


if name == "__main__":
    main()
