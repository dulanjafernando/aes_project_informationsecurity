"""
Graph Generation
Create visualizations for avalanche and performance analysis
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pickle
import numpy as np

def generate_avalanche_graphs():
    """Generate avalanche analysis graphs"""
    
    # Load results
    try:
        with open('results/avalanche_results.pkl', 'rb') as f:
            results = pickle.load(f)
    except FileNotFoundError:
        print("Error: avalanche_results.pkl not found. Run avalanche_comparison.py first.")
        return
    
    # Extract data
    std_pt = results['standard_plaintext']
    mod_pt = results['modified_plaintext']
    std_key = results['standard_key']
    mod_key = results['modified_key']
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Avalanche Effect Analysis', fontsize=16, fontweight='bold')
    
    # Plot 1: Plaintext Avalanche
    ax1 = axes[0, 0]
    ax1.bar(range(len(std_pt)), std_pt, alpha=0.6, label='Standard AES', color='blue')
    ax1.axhline(y=np.mean(std_pt), color='blue', linestyle='--', linewidth=2, label=f'Avg: {np.mean(std_pt):.2f}')
    ax1.set_xlabel('Bit Position')
    ax1.set_ylabel('Bits Changed in Ciphertext')
    ax1.set_title('Standard AES - Plaintext Avalanche')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Modified Plaintext Avalanche
    ax2 = axes[0, 1]
    ax2.bar(range(len(mod_pt)), mod_pt, alpha=0.6, label='Modified AES', color='red')
    ax2.axhline(y=np.mean(mod_pt), color='red', linestyle='--', linewidth=2, label=f'Avg: {np.mean(mod_pt):.2f}')
    ax2.set_xlabel('Bit Position')
    ax2.set_ylabel('Bits Changed in Ciphertext')
    ax2.set_title('Modified AES - Plaintext Avalanche')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # Plot 3: Key Avalanche
    ax3 = axes[1, 0]
    ax3.bar(range(len(std_key)), std_key, alpha=0.6, label='Standard AES', color='green')
    ax3.axhline(y=np.mean(std_key), color='green', linestyle='--', linewidth=2, label=f'Avg: {np.mean(std_key):.2f}')
    ax3.set_xlabel('Bit Position')
    ax3.set_ylabel('Bits Changed in Ciphertext')
    ax3.set_title('Standard AES - Key Avalanche')
    ax3.legend()
    ax3.grid(True, alpha=0.3)
    
    # Plot 4: Modified Key Avalanche
    ax4 = axes[1, 1]
    ax4.bar(range(len(mod_key)), mod_key, alpha=0.6, label='Modified AES', color='orange')
    ax4.axhline(y=np.mean(mod_key), color='orange', linestyle='--', linewidth=2, label=f'Avg: {np.mean(mod_key):.2f}')
    ax4.set_xlabel('Bit Position')
    ax4.set_ylabel('Bits Changed in Ciphertext')
    ax4.set_title('Modified AES - Key Avalanche')
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('results/graphs/avalanche_analysis.png', dpi=300, bbox_inches='tight')
    print("Saved: results/graphs/avalanche_analysis.png")
    
    # Comparison graph
    fig, ax = plt.subplots(figsize=(10, 6))
    
    categories = ['Plaintext\nStandard', 'Plaintext\nModified', 'Key\nStandard', 'Key\nModified']
    averages = [np.mean(std_pt), np.mean(mod_pt), np.mean(std_key), np.mean(mod_key)]
    colors = ['blue', 'red', 'green', 'orange']
    
    bars = ax.bar(categories, averages, color=colors, alpha=0.7, edgecolor='black', linewidth=1.5)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.2f}',
                ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    ax.set_ylabel('Average Bits Changed', fontsize=12)
    ax.set_title('Avalanche Effect Comparison', fontsize=14, fontweight='bold')
    ax.set_ylim([0, max(averages) * 1.15])
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('results/graphs/avalanche_comparison.png', dpi=300, bbox_inches='tight')
    print("Saved: results/graphs/avalanche_comparison.png")

def generate_performance_graphs():
    """Generate performance analysis graphs"""
    
    # Load results
    try:
        with open('results/performance_results.pkl', 'rb') as f:
            results = pickle.load(f)
    except FileNotFoundError:
        print("Error: performance_results.pkl not found. Run performance_comparison.py first.")
        return
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle('Performance Comparison', fontsize=16, fontweight='bold')
    
    # Extract data
    sizes = list(results['encryption'].keys())
    std_enc_times = [results['encryption'][s]['standard']['time'] for s in sizes]
    mod_enc_times = [results['encryption'][s]['modified']['time'] for s in sizes]
    std_dec_times = [results['decryption'][s]['standard']['time'] for s in sizes]
    mod_dec_times = [results['decryption'][s]['modified']['time'] for s in sizes]
    
    # Plot 1: Encryption Time
    ax1 = axes[0]
    x = np.arange(len(sizes))
    width = 0.35
    
    bars1 = ax1.bar(x - width/2, std_enc_times, width, label='Standard AES', color='blue', alpha=0.7)
    bars2 = ax1.bar(x + width/2, mod_enc_times, width, label='Modified AES', color='red', alpha=0.7)
    
    ax1.set_xlabel('Plaintext Size (bytes)', fontsize=11)
    ax1.set_ylabel('Time (seconds)', fontsize=11)
    ax1.set_title('Encryption Time (10,000 iterations)', fontsize=12)
    ax1.set_xticks(x)
    ax1.set_xticklabels(sizes)
    ax1.legend()
    ax1.grid(True, alpha=0.3, axis='y')
    
    # Plot 2: Decryption Time
    ax2 = axes[1]
    
    bars3 = ax2.bar(x - width/2, std_dec_times, width, label='Standard AES', color='green', alpha=0.7)
    bars4 = ax2.bar(x + width/2, mod_dec_times, width, label='Modified AES', color='orange', alpha=0.7)
    
    ax2.set_xlabel('Plaintext Size (bytes)', fontsize=11)
    ax2.set_ylabel('Time (seconds)', fontsize=11)
    ax2.set_title('Decryption Time (10,000 iterations)', fontsize=12)
    ax2.set_xticks(x)
    ax2.set_xticklabels(sizes)
    ax2.legend()
    ax2.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    plt.savefig('results/graphs/performance_time.png', dpi=300, bbox_inches='tight')
    print("Saved: results/graphs/performance_time.png")
    
    # Throughput comparison
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle('Throughput Comparison', fontsize=16, fontweight='bold')
    
    # Extract throughput
    std_enc_tp = [results['encryption'][s]['standard']['throughput'] for s in sizes]
    mod_enc_tp = [results['encryption'][s]['modified']['throughput'] for s in sizes]
    std_dec_tp = [results['decryption'][s]['standard']['throughput'] for s in sizes]
    mod_dec_tp = [results['decryption'][s]['modified']['throughput'] for s in sizes]
    
    # Plot 1: Encryption Throughput
    ax1 = axes[0]
    ax1.plot(range(len(sizes)), std_enc_tp, marker='o', linewidth=2, markersize=8, label='Standard AES', color='blue')
    ax1.plot(range(len(sizes)), mod_enc_tp, marker='s', linewidth=2, markersize=8, label='Modified AES', color='red')
    
    ax1.set_xlabel('Plaintext Size (bytes)', fontsize=11)
    ax1.set_ylabel('Throughput (MB/s)', fontsize=11)
    ax1.set_title('Encryption Throughput', fontsize=12)
    ax1.set_xticks(range(len(sizes)))
    ax1.set_xticklabels(sizes)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Decryption Throughput
    ax2 = axes[1]
    ax2.plot(range(len(sizes)), std_dec_tp, marker='o', linewidth=2, markersize=8, label='Standard AES', color='green')
    ax2.plot(range(len(sizes)), mod_dec_tp, marker='s', linewidth=2, markersize=8, label='Modified AES', color='orange')
    
    ax2.set_xlabel('Plaintext Size (bytes)', fontsize=11)
    ax2.set_ylabel('Throughput (MB/s)', fontsize=11)
    ax2.set_title('Decryption Throughput', fontsize=12)
    ax2.set_xticks(range(len(sizes)))
    ax2.set_xticklabels(sizes)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('results/graphs/performance_throughput.png', dpi=300, bbox_inches='tight')
    print("Saved: results/graphs/performance_throughput.png")

if __name__ == '__main__':
    import os
    
    # Create results directory if it doesn't exist
    os.makedirs('results/graphs', exist_ok=True)
    
    print("Generating graphs...")
    print()
    
    generate_avalanche_graphs()
    print()
    generate_performance_graphs()
    
    print("\nAll graphs generated successfully!")
