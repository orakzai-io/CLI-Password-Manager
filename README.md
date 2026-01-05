# CLI-Based Password Manager
    #### Video Demo:  <https://youtu.be/_FygDXhwW2M?si=dgnjxYOSekpctnRf>
    #### Description:
    This is a **CLI-based password manager** that can generate, manage, save, and encrypt passwords locally on your computer.
It is built with **Python** and uses the **cryptography** library (Fernet) for encryption and the **secrets** module for secure password generation.

###  Main Components

#### 1. `main()`

The program starts execution from the `main()` function, which is called using a **main guard** (`if __name__ == "__main__":`).
This function coordinates all other functions step by step for smooth execution.

#### 2. `get_user_input()`
Handles user input for four essential values:
 **Password length** (must be a positive integer ≥ 12)
 **Note** (used for identification, cannot be empty)
 **Password file path** (where to save encrypted passwords)
 **Key file path** (where to store the encryption key)
If any input is invalid or empty, the program exits with an appropriate error message.

#### 3. `path_exist()`
Validates file paths.
 Returns `"Invalid Path"` if the input is not a string.
 Uses `Path.exists()` for verification and handles exceptions (`ValueError`, `TypeError`, `OSError`).

#### 4. `generate_password()`
Generates a secure password using Python’s **secrets** library, which is more secure than `random`.
The password includes **letters, digits, and special characters (!%$&*@#)**.

#### 5. `get_key()`
Handles the encryption key.
 If the key file already exists and is valid (44 bytes), it loads the key.
 Otherwise, it generates a new Fernet key and saves it securely to the given path.


#### 6. `save_password()`
Encrypts and saves passwords locally.
 Creates a formatted new entry containing the password and note.
 Checks that the key is valid (44 bytes).
 If the password file is empty → encrypts and writes the first password.
 If not empty → decrypts existing data, appends the new entry, and re-encrypts it.
 Returns status messages accordingly.

---

###  Displaying Passwords
A separate script `display_pass.py` allows you to **view saved passwords**.
By providing the correct key path and encrypted file path, it decrypts and displays passwords neatly in the terminal.
Incorrect paths or keys will raise explicit errors.

###  Unit Tests
All core functionalities are tested in `test_project.py` using **pytest** and **tmp_path** for temporary directories.
Tested functions:
 `path_exist()`
 `get_key()`
 `save_password()`
