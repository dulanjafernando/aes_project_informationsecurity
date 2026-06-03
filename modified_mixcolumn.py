"""
Modified MixColumn Implementation
Derives MixColumn matrix from session key using XOR operations
"""

import numpy as np
import aes_standard
import aes_modified
import aes_core

# Standard AES MixColumn Matrix
STANDARD_MATRIX = [
    [0x02, 0x03, 0x01, 0x01],
    [0x01, 0x02, 0x03, 0x01],
    [0x01, 0x01, 0x02, 0x03],
    [0x03, 0x01, 0x01, 0x02]
]

def extract_subkey_bytes(key):
    """Extract first 4 bytes from key to use for matrix modification"""
    key = key[:16] if len(key) >= 16 else key + b'\x00' * (16 - len(key))
    # Use first 4 bytes of the key
    return [key[i] for i in range(4)]

def derive_modified_matrix(key):
    """
    Derive modified MixColumn matrix by XORing standard matrix with key bytes
    
    M' = M XOR (K1, K2, K3, K4)
    
    Where:
    - M is standard MixColumn matrix
    - K1, K2, K3, K4 are bytes from the key
    - Each row i is XORed with Ki
    """
    subkey_bytes = extract_subkey_bytes(key)
    
    modified_matrix = []
    for row_idx, row in enumerate(STANDARD_MATRIX):
        subkey_byte = subkey_bytes[row_idx % len(subkey_bytes)]
        modified_row = [val ^ subkey_byte for val in row]
        modified_matrix.append(modified_row)
    
    return modified_matrix

def check_invertibility(matrix):
    """
    Check if matrix is invertible in GF(256)
    A matrix is invertible if its determinant is non-zero
    """
    try:
        # Convert to numpy array for determinant calculation
        M = np.array(matrix, dtype=np.uint8)
        
        # For GF(256), we check in regular arithmetic first
        # A non-zero determinant in mod 256 suggests invertibility
        det = int(np.linalg.det(M.astype(float))) % 256
        
        return det != 0
    except:
        return False

def encrypt_standard(plaintext, key):
    """Standard AES-128 encryption"""
    return aes_standard.encrypt(plaintext, key)

def decrypt_standard(ciphertext, key):
    """Standard AES-128 decryption"""
    return aes_standard.decrypt(ciphertext, key)

def encrypt_modified(plaintext, key):
    """Modified AES with key-derived MixColumn matrix"""
    return aes_modified.encrypt(plaintext, key)

def decrypt_modified(ciphertext, key):
    """Modified AES decryption with key-derived MixColumn matrix"""
    return aes_modified.decrypt(ciphertext, key)

def display_matrix(matrix, name):
    """Display matrix in formatted way"""
    print(f"\n{name}:")
    for row in matrix:
        print(f"  [{', '.join(f'0x{val:02x}' for val in row)}]")

def test_modification(plaintext, key):
    """Test and compare standard vs modified AES"""
    
    print("\n" + "="*70)
    print("MODIFIED MixColumn TEST")
    print("="*70)
    
    # Extract and display key bytes
    subkey_bytes = extract_subkey_bytes(key)
    print(f"\nKey: {key.hex()}")
    print(f"Subkey Bytes: {[f'0x{b:02x}' for b in subkey_bytes]}")
    
    # Display matrices
    display_matrix(STANDARD_MATRIX, "Standard MixColumn Matrix (M)")
    
    modified_matrix = derive_modified_matrix(key)
    display_matrix(modified_matrix, "Modified MixColumn Matrix (M')")
    
    # Check invertibility
    is_invertible = check_invertibility(modified_matrix)
    print(f"\nMatrix Invertibility: {'YES' if is_invertible else 'NO'}")
    
    # Encryption test
    print(f"\nPlaintext: {plaintext}")
    
    c_standard = encrypt_standard(plaintext, key)
    c_modified = encrypt_modified(plaintext, key)
    
    print(f"\n--- Encryption Results ---")
    print(f"Standard AES Ciphertext:  {c_standard.hex()}")
    print(f"Modified AES Ciphertext:  {c_modified.hex()}")
    print(f"Ciphertexts Different:    {'YES' if c_standard != c_modified else 'NO'}")
    
    # Decryption test
    print(f"\n--- Decryption Results ---")
    p_standard = decrypt_standard(c_standard, key)
    p_modified = decrypt_modified(c_modified, key)
    
    print(f"Decrypted (Standard):     {p_standard}")
    print(f"Decrypted (Modified):     {p_modified}")
    print(f"Standard Match:           {'YES' if p_standard == plaintext else 'NO'}")
    print(f"Modified Match:           {'YES' if p_modified == plaintext else 'NO'}")
    
    # Avalanche test
    print(f"\n--- Avalanche Effect Test ---")
    plaintext_bytes = bytearray(plaintext)
    plaintext_bytes[0] ^= 0x01  # Flip first bit
    p2 = bytes(plaintext_bytes)
    
    c2_standard = encrypt_standard(p2, key)
    c2_modified = encrypt_modified(p2, key)
    
    bits_changed_standard = sum(bin(b1 ^ b2).count('1') for b1, b2 in zip(c_standard, c2_standard))
    bits_changed_modified = sum(bin(b1 ^ b2).count('1') for b1, b2 in zip(c_modified, c2_modified))
    
    print(f"Bits Changed (Standard): {bits_changed_standard} / 128")
    print(f"Bits Changed (Modified): {bits_changed_modified} / 128")
    
    print("\n" + "="*70)

def encrypt_custom(custom_plaintext, custom_key):
    """
    Encrypt custom plaintext with both standard and modified AES
    
    Usage:
    encrypt_custom(b'YourText12345678', b'YourKey1234567890')
    """
    # Ensure proper length
    if len(custom_plaintext) > 16:
        custom_plaintext = custom_plaintext[:16]
    if len(custom_plaintext) < 16:
        custom_plaintext = custom_plaintext + b' ' * (16 - len(custom_plaintext))
    
    if len(custom_key) > 16:
        custom_key = custom_key[:16]
    if len(custom_key) < 16:
        custom_key = custom_key + b' ' * (16 - len(custom_key))
    
    print("\n" + "="*70)
    print("CUSTOM PLAINTEXT ENCRYPTION")
    print("="*70)
    
    print(f"\nKey:       {custom_key}")
    print(f"Plaintext: {custom_plaintext}")
    
    # Encrypt with both
    c_standard = encrypt_standard(custom_plaintext, custom_key)
    c_modified = encrypt_modified(custom_plaintext, custom_key)
    
    # Decrypt to verify
    p_standard = decrypt_standard(c_standard, custom_key)
    p_modified = decrypt_modified(c_modified, custom_key)
    
    print(f"\n--- Standard AES ---")
    print(f"Ciphertext: {c_standard.hex()}")
    print(f"Decrypted:  {p_standard}")
    print(f"Match:      {'YES' if p_standard == custom_plaintext else 'NO'}")
    
    print(f"\n--- Modified AES ---")
    print(f"Ciphertext: {c_modified.hex()}")
    print(f"Decrypted:  {p_modified}")
    print(f"Match:      {'YES' if p_modified == custom_plaintext else 'NO'}")
    
    print(f"\n--- Comparison ---")
    print(f"Ciphertexts Different: {'YES' if c_standard != c_modified else 'NO'}")
    
    print("\n" + "="*70)

if __name__ == '__main__':
    # ===== CUSTOM PLAIN TEXT INPUT =====
    print('Enter a custom key (max 16 characters). Leave empty to use default:')
    key_input = input('Key: ').strip()
    if not key_input:
        key_input = 'MySecureKey12345'
    
    print('Enter a custom plaintext (max 16 characters). Leave empty to use default:')
    plaintext_input = input('Plaintext: ').strip()
    if not plaintext_input:
        plaintext_input = 'SecretMessage123'
    
    custom_key = key_input.encode('utf-8')[:16]
    custom_plaintext = plaintext_input.encode('utf-8')
    
    encrypt_custom(custom_plaintext, custom_key)
    
    # Or run full tests
    print('\n\n')
    key1 = b'1234567890123456'
    plaintext1 = b'abcdefghijklmnop'
    test_modification(plaintext1, key1)
