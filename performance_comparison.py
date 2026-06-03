"""
Performance Comparison
Measure encryption/decryption speed for Standard AES and Modified AES
"""

import aes_standard
import aes_modified
import time
import random

def measure_encryption_time(encrypt_func, plaintext_size=16, num_iterations=10000):
    """Measure time to encrypt multiple blocks"""
    key = b'1234567890123456'
    plaintext = b'a' * plaintext_size
    
    start_time = time.perf_counter()
    for _ in range(num_iterations):
        encrypt_func(plaintext, key)
    end_time = time.perf_counter()
    
    elapsed = end_time - start_time
    throughput = (plaintext_size * num_iterations) / (elapsed * 1024 * 1024)  # MB/s
    
    return elapsed, throughput, num_iterations

def measure_decryption_time(encrypt_func, decrypt_func, plaintext_size=16, num_iterations=10000):
    """Measure time to decrypt multiple blocks"""
    key = b'1234567890123456'
    plaintext = b'a' * plaintext_size
    ciphertext = encrypt_func(plaintext, key)
    
    start_time = time.perf_counter()
    for _ in range(num_iterations):
        decrypt_func(ciphertext, key)
    end_time = time.perf_counter()
    
    elapsed = end_time - start_time
    throughput = (plaintext_size * num_iterations) / (elapsed * 1024 * 1024)  # MB/s
    
    return elapsed, throughput, num_iterations

# Main testing
if __name__ == '__main__':
    print("=" * 70)
    print("PERFORMANCE COMPARISON - STANDARD AES vs MODIFIED AES")
    print("=" * 70)
    
    # Test parameters
    num_iterations = 10000
    plaintext_sizes = [16, 64, 256, 1024]
    
    results = {
        'encryption': {},
        'decryption': {}
    }
    
    # Encryption benchmarks
    print("\nENCRYPTION BENCHMARKS")
    print("-" * 70)
    print(f"{'Plaintext Size':<20} {'Implementation':<20} {'Time (s)':<15} {'Throughput (MB/s)':<15}")
    print("-" * 70)
    
    for size in plaintext_sizes:
        std_time, std_tp, _ = measure_encryption_time(aes_standard.encrypt, size, num_iterations)
        mod_time, mod_tp, _ = measure_encryption_time(aes_modified.encrypt, size, num_iterations)
        
        results['encryption'][size] = {
            'standard': {'time': std_time, 'throughput': std_tp},
            'modified': {'time': mod_time, 'throughput': mod_tp}
        }
        
        print(f"{size:<20} {'Standard AES':<20} {std_time:<15.4f} {std_tp:<15.2f}")
        print(f"{'':<20} {'Modified AES':<20} {mod_time:<15.4f} {mod_tp:<15.2f}")
        
        overhead_pct = ((mod_time - std_time) / std_time) * 100
        print(f"{'':<20} {'Overhead':<20} {overhead_pct:>14.2f}%")
        print()
    
    # Decryption benchmarks
    print("\nDECRYPTION BENCHMARKS")
    print("-" * 70)
    print(f"{'Plaintext Size':<20} {'Implementation':<20} {'Time (s)':<15} {'Throughput (MB/s)':<15}")
    print("-" * 70)
    
    for size in plaintext_sizes:
        std_time, std_tp, _ = measure_decryption_time(
            aes_standard.encrypt, aes_standard.decrypt, size, num_iterations
        )
        mod_time, mod_tp, _ = measure_decryption_time(
            aes_modified.encrypt, aes_modified.decrypt, size, num_iterations
        )
        
        results['decryption'][size] = {
            'standard': {'time': std_time, 'throughput': std_tp},
            'modified': {'time': mod_time, 'throughput': mod_tp}
        }
        
        print(f"{size:<20} {'Standard AES':<20} {std_time:<15.4f} {std_tp:<15.2f}")
        print(f"{'':<20} {'Modified AES':<20} {mod_time:<15.4f} {mod_tp:<15.2f}")
        
        overhead_pct = ((mod_time - std_time) / std_time) * 100
        print(f"{'':<20} {'Overhead':<20} {overhead_pct:>14.2f}%")
        print()
    
    # Summary
    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    
    avg_enc_overhead = 0
    avg_dec_overhead = 0
    
    for size in plaintext_sizes:
        enc_std = results['encryption'][size]['standard']['time']
        enc_mod = results['encryption'][size]['modified']['time']
        dec_std = results['decryption'][size]['standard']['time']
        dec_mod = results['decryption'][size]['modified']['time']
        
        avg_enc_overhead += ((enc_mod - enc_std) / enc_std) * 100
        avg_dec_overhead += ((dec_mod - dec_std) / dec_std) * 100
    
    avg_enc_overhead /= len(plaintext_sizes)
    avg_dec_overhead /= len(plaintext_sizes)
    
    print(f"\nAverage Encryption Overhead:  {avg_enc_overhead:.2f}%")
    print(f"Average Decryption Overhead:  {avg_dec_overhead:.2f}%")
    
    # Save results
    import pickle
    with open('results/performance_results.pkl', 'wb') as f:
        pickle.dump(results, f)
    
    print("\nResults saved to results/performance_results.pkl")
