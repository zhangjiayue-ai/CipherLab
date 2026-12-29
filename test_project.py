from project import c_encrypt, c_decrypt, c_brute_force_attack
import pytest

def test_c_encrypt():
    assert c_encrypt("Hello, World! 123", 3) == "Khoor, Zruog! 123"
    assert c_encrypt("xyz", 3) == "abc"
    assert c_encrypt("Python", 0) == "Python"
    with pytest.raises(ValueError):
        c_encrypt("Python",100)
        c_encrypt("Python", "cat")

def test_c_decrypt():
    encrypted = c_encrypt("Python", 3)
    assert c_decrypt(encrypted, 3) == "Python"
    assert c_decrypt("abc", 3) == "xyz"
    assert c_decrypt("Python", 0) == "Python"
    with pytest.raises(ValueError):
        c_decrypt("Python", 100)
        c_decrypt("Python", "cat")

def test_c_brute_force_attack():
    results = c_brute_force_attack("Hello")
    assert len(results) == 26
    assert results[0] == "Hello"
    assert results[1] == "Gdkkn"
    assert results[3] == "Ebiil"
    assert results[25] == "Ifmmp"
