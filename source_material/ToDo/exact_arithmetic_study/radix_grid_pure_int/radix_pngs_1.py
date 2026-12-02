# @title
import numpy as np
import matplotlib.pyplot as plt
import math

# Prepare data matrices
size = 256
coprime_mask = np.zeros((size, size, 3))
exact_only_mask = np.zeros((size, size, 3))
hamming_ecw_heatmap = np.zeros((size, size))

# Extract grid details
for r_idx, row in enumerate(grid):
    for c_idx, cell in enumerate(row):
        # Map 1-based math coordinates to 0-based pixel indexes (y-axis: n, x-axis: d)
        y, x = r_idx, c_idx 
        n, d = cell['n'], cell['d']
        g = math.gcd(n, d)
        
        # Retrieve colors as normalized RGB (0 to 1)
        hex_col = cell['hex_color'].lstrip('#')
        rgb = np.array([int(hex_col[i:i+2], 16) / 255.0 for i in (0, 2, 4)])
        
        # Layer 1: Coprime Pairs Only (gcd = 1)
        if g == 1:
            coprime_mask[y, x] = rgb
        else:
            coprime_mask[y, x] = [0, 0, 0] # Black for non-coprime
            
        # Layer 2: Exact Decidables Only
        if cell['is_exact']:
            exact_only_mask[y, x] = [0, 1.0, 0] # Vibrant Green
        else:
            exact_only_mask[y, x] = [0, 0, 0]
            
        # Layer 3: Hamming Weight (ECW) mapping
        hamming_ecw_heatmap[y, x] = cell['hamming_weight_ecw']

# Plot & save Coprime Layer
plt.figure(figsize=(8, 8), dpi=300)
plt.imshow(coprime_mask, origin='lower', extent=[1, size, 1, size])
plt.title("Radix Grid Layer: Coprimes Only [gcd(n, d) = 1]", fontsize=12)
plt.xlabel("Denominator (d)")
plt.ylabel("Numerator (n)")
plt.savefig("radix_coprimes_only.png", bbox_inches='tight', pad_inches=0.1)
plt.show()

# Plot & save Exact Decidables
plt.figure(figsize=(8, 8), dpi=300)
plt.imshow(exact_only_mask, origin='lower', extent=[1, size, 1, size])
plt.title("Radix Grid Layer: Base-10 Exact Decidables (Green)", fontsize=12)
plt.xlabel("Denominator (d)")
plt.ylabel("Numerator (n)")
plt.savefig("radix_exact_only.png", bbox_inches='tight', pad_inches=0.1)
plt.show()

# Plot & save Hamming Weight Heatmap
plt.figure(figsize=(9, 8), dpi=300)
plt.imshow(hamming_ecw_heatmap, cmap='inferno', origin='lower', extent=[1, size, 1, size])
plt.colorbar(label='Hamming Weight (ECW)')
plt.title("Radix Grid Layer: Error-Correction Weight (ECW) Heatmap", fontsize=12)
plt.xlabel("Denominator (d)")
plt.ylabel("Numerator (n)")
plt.savefig("radix_ecw_heatmap.png", bbox_inches='tight', pad_inches=0.1)
plt.show()

print("Saved layers: radix_coprimes_only.png, radix_exact_only.png, and radix_ecw_heatmap.png")