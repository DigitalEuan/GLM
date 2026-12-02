import math
import json
import csv

def generate_pure_integer_radix_grid(size=256, precision_k=6):
    grid_data = []
    multiplier = 10 ** precision_k
    
    for n in range(1, size + 1):
        row = []
        for d in range(1, size + 1):
            # 1. Reduce fraction to lowest terms (Pure Integer)
            g = math.gcd(n, d)
            n_prime = n // g
            d_prime = d // g
            
            # 2. Check if Base-10 can resolve it exactly (only prime factors 2 and 5)
            temp_d = d_prime
            while temp_d % 2 == 0: temp_d //= 2
            while temp_d % 5 == 0: temp_d //= 5
            
            if temp_d == 1:
                # Exact representation: Zero noise
                remainder = 0
                delta_string = "0." + "0" * precision_k
                intensity_255 = 0
                hex_color = "#00FF00"
                ecw = 0
            else:
                # 3. Calculate exact remainder using pure integer modulo
                remainder = (n_prime * multiplier) % d_prime
                
                # 4. Format exact delta as a string (NO FLOATS)
                # e.g., if remainder=1, k=6 -> "0.000001"
                delta_string = f"0.{remainder:0{precision_k}d}"
                
                # 5. Calculate color intensity using pure integer math
                # Maps remainder (0 to d_prime-1) to a 0-255 scale
                intensity_255 = (remainder * 255) // (d_prime - 1)
                
                # 6. Generate Hex Color (Red=255, Green=255-intensity, Blue=0)
                green_val = 255 - intensity_255
                hex_color = f"#{255:02X}{green_val:02X}00"
                
                # 7. Calculate Hamming Weight (Error-Correction Weight)
                ecw = bin(remainder).count('1')
            
            cell = {
                "n": n,
                "d": d,
                "is_exact": (temp_d == 1),
                "remainder": remainder,
                "delta_numerator": remainder,
                "delta_denominator": multiplier,
                "delta_exact_string": delta_string,
                "intensity_0_to_255": intensity_255,
                "hex_color": hex_color,
                "hamming_weight_ecw": ecw
            }
            row.append(cell)
        grid_data.append(row)
    
    return grid_data

# --- Execution ---
# Let's test with a high precision (k=12) to prove no float bleed occurs
print("Generating 256x256 Radix Grid with k=12 precision (Pure Integer)...")
grid = generate_pure_integer_radix_grid(size=256, precision_k=12)

# Output 1: JSON (Structured Data for UBP / AI Memory Systems)
with open("radix_grid_pure_int.json", "w") as f:
    json.dump(grid, f, indent=2)
print("Saved radix_grid_pure_int.json")

# Output 2: Visual CSV (For spreadsheet conditional formatting)
with open("radix_grid_pure_int.csv", "w", newline="") as f:
    writer = csv.writer(f)
    header = ["n\\d"] + [str(d) for d in range(1, 257)]
    writer.writerow(header)
    for row in grid:
        csv_row = [row[0]["n"]] + [cell["hex_color"] for cell in row]
        writer.writerow(csv_row)
print("Saved radix_grid_pure_int.csv")

# Quick Stats
total_cells = 256 * 256
exact_cells = sum(1 for row in grid for cell in row if cell["is_exact"])
max_ecw = max(cell["hamming_weight_ecw"] for row in grid for cell in row)
print(f"Total: {total_cells} | Exact: {exact_cells} | Noisy: {total_cells - exact_cells} | Max ECW: {max_ecw}")