import secrets
import string
import sys
import os
from pathlib import Path
from cryptography.fernet import Fernet

def main():
    #  Get user input
    length, note, password_file_path, key_file_path = get_user_input()

    # check if path is correct
    path_exist(password_file_path, key_file_path)

    # Generate new password
    new_password = generate_password(length)

    # getting the key
    key = get_key(key_file_path)

    # Save new password
    save_password(password_file_path,key, new_password, note)

    print("Password saved successfully.")


def get_user_input():
    # Collect and validate user input.
    try:
        length = int(input("Enter password length: "))
        if length < 12:
            sys.exit("Length must be minimum 12")
    except ValueError:
        sys.exit("Invalid input. Must be a number")

    note = input("Enter a note for this password: ")

    password_file_path = Path(input("Enter full path for password: ").strip())
    key_file_path = Path(input("Enter full path for key: ").strip())

    if  not  all([length, note, password_file_path, key_file_path]):
        sys.exit("Empty Input detected")
    else:
        return length, note, password_file_path, key_file_path

def path_exist(password_file_path, key_file_path):
        # check if the path is correct
        if  not isinstance(password_file_path,(str,Path)) or not  isinstance(key_file_path,(str,Path)):
            return "Invalid Path"
        if password_file_path == "" or key_file_path == "":
            return "Invalid Path"
        try:
            password_file_path = Path(password_file_path)
            key_file_path = Path(key_file_path)

            if   password_file_path.exists() and   key_file_path.exists():
                return True
            else:
                return "Invalid Path"
        except (ValueError,TypeError,OSError):
             return "Invalid Path"


def generate_password(length):
    # Generate a random  password.
    alphabet = string.ascii_letters + string.digits + '!%$&*@#'
    return "".join(secrets.choice(alphabet) for _ in range(length))


def get_key(key_file_path):
    key_file_path = Path(key_file_path)

    # Generate a new key if file is empty or invalid
    try:
        key = key_file_path.read_bytes()
    except Exception as e:
        raise ValueError(f"Cannot read key file: {e}")

    if len(key) != 44:
        # File is empty or corrupted thus generate new key
        key = Fernet.generate_key()
        try:
            with open(key_file_path, 'wb') as f:
                f.write(key)
                f.flush()
                os.fsync(f.fileno())
        except Exception as e:
            raise ValueError(f"Cannot write key file: {e}")

        key_check = key_file_path.read_bytes()
        if key_check != key:
            raise ValueError("Failed to write key correctly. File may be on a delayed/virtual system.")

        print("Generated new Fernet key and saved to file.")
    else:
        print("Loaded existing Fernet key from file.")

    return key


def save_password(password_file_path, key, new_password, note):

    new_entry = f"Password: {new_password}\nNote: {note}\n\n".encode()
    password_file_path = Path(password_file_path)
    if not key or len(key) != 44:  # Fernet keys are 44-byte base64 strings
         raise ValueError("Key file invalid or empty.")
    fernet = Fernet(key)
    # if in file data exist then read it
    if password_file_path.stat().st_size > 0:
        encrypted_data = password_file_path.read_bytes()
    # if in file data does not exist then just write new ones and encrypt it
    if password_file_path.stat().st_size == 0:
        password_file_path.write_bytes(fernet.encrypt(new_entry))
        return "Your first password saved successfully"
    try:
        encrypted_data = fernet.decrypt(encrypted_data)
    except Exception:
        return "Cannot decrypt existing file. Wrong key or corrupted file."

    combined_data = encrypted_data + new_entry
    password_file_path.write_bytes(fernet.encrypt(combined_data))

if __name__ == "__main__":
    main()
