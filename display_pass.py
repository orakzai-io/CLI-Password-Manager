from cryptography.fernet import Fernet
from pathlib import Path

def main():
    key_path = Path(r"/workspaces/207865512/project/key.env")
    password_path = Path(r"/workspaces/207865512/project/pass.env")

    # Load the key
    key = key_path.read_bytes()
    f = Fernet(key)

    # Decrypt
    encrypted_data = password_path.read_bytes()
    decrypted_data = f.decrypt(encrypted_data).decode("utf-8")
    print(decrypted_data)

    encrypting(f, "my_new_secret_password")

def encrypting(f: Fernet, plaintext: str):
    encrypted = f.encrypt(plaintext.encode("utf-8"))
    print("Re-encrypted data:", encrypted)
    return encrypted

if __name__ == "__main__":
    main()
