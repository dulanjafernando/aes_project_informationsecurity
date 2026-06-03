"""
Standard AES-128 Encryption
Using PyCryptodome library (tested and reliable)
"""

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

def encrypt_block(plaintext, key):
    """Encrypt a single 16-byte block"""
    cipher = AES.new(key[:16], AES.MODE_ECB)
    return cipher.encrypt(plaintext)

def decrypt_block(ciphertext, key):
    """Decrypt a single 16-byte block"""
    cipher = AES.new(key[:16], AES.MODE_ECB)
    return cipher.decrypt(ciphertext)

def encrypt(plaintext, key):
    """Encrypt plaintext with PKCS7 padding"""
    key = key[:16]
    if len(key) < 16:
        key = key + b'\x00' * (16 - len(key))
    
    padded = pad(plaintext, 16)
    cipher = AES.new(key, AES.MODE_ECB)
    return cipher.encrypt(padded)

def decrypt(ciphertext, key):
    """Decrypt ciphertext and remove PKCS7 padding"""
    key = key[:16]
    if len(key) < 16:
        key = key + b'\x00' * (16 - len(key))
    
    cipher = AES.new(key, AES.MODE_ECB)
    decrypted = cipher.decrypt(ciphertext)
    return unpad(decrypted, 16)

# Test
if __name__ == '__main__':
    key = b'1234567890123456'
    plaintext = b'abcdefghijklmnop'
    
    ciphertext = encrypt(plaintext, key)
    print("Plaintext: ", plaintext)
    print("Ciphertext:", ciphertext.hex())
    
    decrypted = decrypt(ciphertext, key)
    print("Decrypted: ", decrypted)
    print("Match: ", plaintext == decrypted)
