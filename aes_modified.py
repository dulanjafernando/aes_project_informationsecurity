"""
Modified AES-128 with Key-Derived MixColumn Matrix
Uses a custom MixColumn matrix derived from the first round subkey.
"""
from aes_core import encrypt_ecb, decrypt_ecb


def encrypt(plaintext, key):
    """Encrypt using AES with derived MixColumn matrix."""
    return encrypt_ecb(plaintext, key, use_derived_matrix=True)


def decrypt(ciphertext, key):
    """Decrypt using AES with derived MixColumn matrix."""
    return decrypt_ecb(ciphertext, key, use_derived_matrix=True)


if __name__ == '__main__':
    key = b'1234567890123456'
    plaintext = b'abcdefghijklmnop'
    ct = encrypt(plaintext, key)
    print("Modified AES Ciphertext:", ct.hex())
    pt = decrypt(ct, key)
    print("Decrypted: ", pt)
    print("Match:     ", pt == plaintext)
