"""
Avalanche Effect Testing
Compare avalanche properties between Standard AES and Modified AES
"""

import aes_standard
import aes_modified
from collections import defaultdict
import random

def hamming_distance(a, b):
    """Calculate Hamming distance between two bytes"""
    xor = a ^ b
    count = 0
    while xor:
        count += xor & 1
        xor >>= 1
    return count

def test_avalanche_effect(encrypt_func, plaintext, key, num_tests=100):
    """
    Test avalanche effect by flipping each bit in plaintext and measuring
    the number of bits that change in the ciphertext.
    
    Returns: list of bit changes for each bit position tested
    """
    bit_changes = []
    original_ct = encrypt_func(plaintext, key)
    
    for bit_pos in range(len(plaintext) * 8):
        byte_pos = bit_pos // 8
        bit_in_byte = bit_pos % 8
        
        # Flip the bit
        plaintext_list = bytearray(plaintext)
        plaintext_list[byte_pos] ^= (1 << bit_in_byte)
        modified_plaintext = bytes(plaintext_list)
        
        # Encrypt modified plaintext
        modified_ct = encrypt_func(modified_plaintext, key)
        
        # Calculate Hamming distance
        hd = 0
        for i in range(len(original_ct)):
            hd += hamming_distance(original_ct[i], modified_ct[i])
        
        bit_changes.append(hd)
    
    return bit_changes

def test_key_avalanche(encrypt_func, plaintext, key, num_tests=100):
    """Test avalanche effect by flipping each bit in the key"""
    bit_changes = []
    original_ct = encrypt_func(plaintext, key)
    
    for bit_pos in range(len(key) * 8):
        byte_pos = bit_pos // 8
        bit_in_byte = bit_pos % 8
        
        # Flip the bit in key
        key_list = bytearray(key)
        key_list[byte_pos] ^= (1 << bit_in_byte)
        modified_key = bytes(key_list)
        
        # Encrypt with modified key
        modified_ct = encrypt_func(plaintext, modified_key)
        
        # Calculate Hamming distance
        hd = 0
        for i in range(len(original_ct)):
            hd += hamming_distance(original_ct[i], modified_ct[i])
        
        bit_changes.append(hd)
    
    return bit_changes

def analyze_results(bit_changes, name):
    """Analyze and print avalanche test results"""
    avg_changes = sum(bit_changes) / len(bit_changes)
    min_changes = min(bit_changes)
    max_changes = max(bit_changes)
    
    print(f"\n{name}:")
    print(f"  Average bits changed: {avg_changes:.2f}")
    print(f"  Min bits changed:     {min_changes}")
    print(f"  Max bits changed:     {max_changes}")
    print(f"  Total tests:          {len(bit_changes)}")
    
    return {
        'avg': avg_changes,
        'min': min_changes,
        'max': max_changes,
        'count': len(bit_changes),
        'data': bit_changes
    }

# Main testing
if __name__ == '__main__':
    print("=" * 60)
    print("AVALANCHE EFFECT ANALYSIS")
    print("=" * 60)
    
    # Test parameters
    key = b'1234567890123456'
    plaintext = b'abcdefghijklmnop'
    
    print("\nTest Setup:")
    print(f"  Key:       {key.hex()}")
    print(f"  Plaintext: {plaintext.hex()}")
    
    # Plaintext avalanche tests
    print("\n" + "=" * 60)
    print("PLAINTEXT AVALANCHE TESTS")
    print("=" * 60)
    
    std_plaintext_results = test_avalanche_effect(aes_standard.encrypt, plaintext, key)
    mod_plaintext_results = test_avalanche_effect(aes_modified.encrypt, plaintext, key)
    
    std_pt_analysis = analyze_results(std_plaintext_results, "Standard AES")
    mod_pt_analysis = analyze_results(mod_plaintext_results, "Modified AES")
    
    # Key avalanche tests
    print("\n" + "=" * 60)
    print("KEY AVALANCHE TESTS")
    print("=" * 60)
    
    std_key_results = test_key_avalanche(aes_standard.encrypt, plaintext, key)
    mod_key_results = test_key_avalanche(aes_modified.encrypt, plaintext, key)
    
    std_key_analysis = analyze_results(std_key_results, "Standard AES")
    mod_key_analysis = analyze_results(mod_key_results, "Modified AES")
    
    # Comparison
    print("\n" + "=" * 60)
    print("COMPARISON")
    print("=" * 60)
    
    print("\nPlaintext Avalanche:")
    print(f"  Standard AES Avg:  {std_pt_analysis['avg']:.2f} bits")
    print(f"  Modified AES Avg:  {mod_pt_analysis['avg']:.2f} bits")
    print(f"  Difference:        {abs(std_pt_analysis['avg'] - mod_pt_analysis['avg']):.2f} bits")
    
    print("\nKey Avalanche:")
    print(f"  Standard AES Avg:  {std_key_analysis['avg']:.2f} bits")
    print(f"  Modified AES Avg:  {mod_key_analysis['avg']:.2f} bits")
    print(f"  Difference:        {abs(std_key_analysis['avg'] - mod_key_analysis['avg']):.2f} bits")
    
    # Save results for graphing
    import pickle
    results = {
        'standard_plaintext': std_plaintext_results,
        'modified_plaintext': mod_plaintext_results,
        'standard_key': std_key_results,
        'modified_key': mod_key_results,
        'std_pt_analysis': std_pt_analysis,
        'mod_pt_analysis': mod_pt_analysis,
        'std_key_analysis': std_key_analysis,
        'mod_key_analysis': mod_key_analysis,
    }
    
    with open('results/avalanche_results.pkl', 'wb') as f:
        pickle.dump(results, f)
    
    print("\nResults saved to results/avalanche_results.pkl")
