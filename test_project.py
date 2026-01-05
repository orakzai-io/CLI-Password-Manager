from project import path_exist,save_password,get_key
import pytest
from pathlib import Path
from cryptography.fernet import Fernet
import os
import tempfile


def  test_path_exist():
    assert path_exist(1,1) == "Invalid Path"
    assert path_exist("","key.txt") == "Invalid Path"
    assert path_exist("password.txt","") == "Invalid Path"
    with tempfile.TemporaryDirectory() as tmpdir:
        pw = Path(tmpdir) / "password.txt"
        key = Path(tmpdir) / "key.txt"
        pw.touch()
        key.touch()
        assert path_exist(pw, key) == True

def test_save_password(tmp_path):
    password = tmp_path / "password.env"

    password.touch()

    key = Fernet.generate_key()

    assert save_password(password,key,"its mine",'password1') == 'Your first password saved successfully'

    fernet = Fernet(key)
    encrypted_data = password.read_bytes()
    decrypted_data = fernet.decrypt(encrypted_data)
    assert b"its mine" in decrypted_data
    assert b"password1" in decrypted_data

def test_corrupt_save_password(tmp_path):
    file = tmp_path / "password.env"

    file.write_bytes(os.urandom(64))

    key = Fernet.generate_key()

    result = save_password(file, key, "pw", "note")
    assert result == "Cannot decrypt existing file. Wrong key or corrupted file."


def test_get_key(tmp_path):
    missing_file = tmp_path / "missing.key"
    with pytest.raises(ValueError, match="Cannot read key file"):
        get_key(missing_file)


def test_get_key_file_empty(tmp_path):
    key_file = tmp_path / "key.key"
    key_file.touch()

    key = get_key(key_file)
    assert isinstance(key, bytes)
    assert key_file.read_bytes() == key

def test_get_key_existing(tmp_path):
    key_file = tmp_path / "key.key"
    original_key = Fernet.generate_key()
    key_file.write_bytes(original_key)

    returned_key = get_key(key_file)
    assert returned_key == original_key

