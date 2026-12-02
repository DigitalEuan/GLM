#!/usr/bin/env python3
"""
UBP Hodge Study — Visualization Scripts
Generates graphs for the LDP paper.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np
import json
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Style
plt.rcParams.update({
    'figure.facecolor': '#0d1117',
    'axes.facecolor': '#161b22',
    'axes.edgecolor': '#30363d',
    'axes.labelcolor': '#c9d1d9',
    'text.color': '#c9d1d9',
    'xtick.color': '#8b949e',
    'ytick.color': '#8b949e',
    'grid.color': '#21262d',
    'grid.alpha': 0.5,
    'font.family': 'monospace',
    'font.size': 11,
})

BLUE = '#58a6ff'
GREEN = '#3fb950'
RED = '#f85149'
YELLOW = '#d29922'
PURPLE = '#bc8cff'
CYAN = '#39d2c0'
ORANGE = '#f0883e'


def fig1_phase_transition():
    """Fig 1: AND closure rate by dimension — the phase transition."""
    dims = [4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]
    rates = [1.000, 1.000, 1.000, 1.000, 1.000, 0.247, 0.078, 0.029, 0.020, 0.012, 0.006]

    fig, ax = plt.subplots(figsize=(10, 6))

    # Color bars: green above transition, red below
    colors = [GREEN if d <= 12 else RED if d >= 14 else YELLOW for d in dims]
    bars = ax.bar(dims, rates, width=1.5, color=colors, alpha=0.85, edgecolor='#30363d', linewidth=0.5)

    # Phase transition line
    ax.axvline(x=13, color=YELLOW, linestyle='--', linewidth=2, alpha=0.7, label='Phase transition (12–14D)')

    # Labels
    ax.set_xlabel('Dimension', fontsize=13)
    ax.set_ylabel('AND Closure Rate', fontsize=13)
    ax.set_title('Fig 1: The Dimensional Phase Transition', fontsize=15, fontweight='bold', pad=15)
    ax.set_xticks(dims)
    ax.set_ylim(-0.05, 1.15)
    ax.legend(loc='upper right', fontsize=10)
    ax.grid(axis='y', alpha=0.3)

    # Annotations
    ax.annotate('Geometry = Algebra', xy=(8, 1.02), fontsize=10, color=GREEN, ha='center')
    ax.annotate('Geometry ≠ Algebra', xy=(20, 0.08), fontsize=10, color=RED, ha='center')

    plt.tight_layout()
    plt.savefig('fig1_phase_transition.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("  ✓ fig1_phase_transition.png")


def fig2_weight_distribution():
    """Fig 2: Codeword weight distribution + forbidden zone."""
    weights = list(range(25))
    cw_dist = {0:1, 8:759, 12:2576, 16:759, 24:1}
    cw_counts = [cw_dist.get(w, 0) for w in weights]

    # NOISE=0 distribution (from exhaustive search)
    noise0_dist = {0:1, 2:36, 4:546, 6:4500, 8:21615, 10:59976, 12:88796,
                   14:59976, 16:21615, 18:4500, 20:546, 22:36, 24:1}
    noise0_counts = [noise0_dist.get(w, 0) for w in weights]

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), gridspec_kw={'height_ratios': [1, 1]})

    # Top: Codeword distribution with forbidden zone
    colors = []
    for w in weights:
        if w in cw_dist:
            colors.append(GREEN)
        else:
            colors.append(RED)
    ax1.bar(weights, cw_counts, color=colors, alpha=0.85, edgecolor='#30363d', linewidth=0.5)
    ax1.set_ylabel('Codeword Count', fontsize=12)
    ax1.set_title('Fig 2a: Codeword Weight Distribution & Forbidden Zone', fontsize=14, fontweight='bold', pad=10)
    ax1.set_xticks(weights)
    ax1.set_yscale('log')
    ax1.set_ylim(0.5, 5000)

    # Legend
    legend_elements = [
        mpatches.Patch(facecolor=GREEN, label='Allowed (codewords exist)'),
        mpatches.Patch(facecolor=RED, label='Forbidden (no codewords)'),
    ]
    ax1.legend(handles=legend_elements, loc='upper right', fontsize=10)

    # Annotate forbidden zone
    ax1.axvspan(-0.5, 7.5, alpha=0.1, color=RED)
    ax1.axvspan(8.5, 11.5, alpha=0.1, color=RED)
    ax1.axvspan(12.5, 15.5, alpha=0.1, color=RED)
    ax1.axvspan(16.5, 23.5, alpha=0.1, color=RED)

    # Bottom: NOISE=0 distribution
    ax2.bar(weights, noise0_counts, color=CYAN, alpha=0.85, edgecolor='#30363d', linewidth=0.5)
    ax2.set_xlabel('Weight (Mass)', fontsize=12)
    ax2.set_ylabel('NOISE=0 Count', fontsize=12)
    ax2.set_title('Fig 2b: NOISE=0 Weight Distribution (262,144 total)', fontsize=14, fontweight='bold', pad=10)
    ax2.set_xticks(weights)

    plt.tight_layout()
    plt.savefig('fig2_weight_distribution.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("  ✓ fig2_weight_distribution.png")


def fig3_nrci_by_weight():
    """Fig 3: NRCI formula — weight = dimension correspondence."""
    from ubp_unified_v5 import UBPSourceCodeParticlePhysics
    pp = UBPSourceCodeParticlePhysics()
    Y = float(pp.Y)

    weights = [0, 1, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]
    nrci_values = [10.0 / (10.0 + w * (Y + 0.125)) for w in weights]

    # Codeword weights
    cw_weights = [0, 8, 12, 16, 24]
    cw_nrci = [10.0 / (10.0 + w * (Y + 0.125)) for w in cw_weights]

    fig, ax = plt.subplots(figsize=(10, 6))

    # Theoretical curve
    ax.plot(weights, nrci_values, '-', color=BLUE, linewidth=2, label='NRCI(d) = 10/(10 + d(Y + 1/8))', alpha=0.8)

    # Codeword points
    ax.scatter(cw_weights, cw_nrci, color=GREEN, s=120, zorder=5, edgecolors='white', linewidth=1.5,
               label='Codeword weights {0,8,12,16,24}')

    # Forbidden zone shading
    for i in range(len(weights)-1):
        if weights[i] not in {0, 8, 12, 16, 24}:
            ax.axvspan(weights[i]-0.3, weights[i]+0.3, alpha=0.15, color=RED)

    ax.set_xlabel('Weight (Effective Dimension)', fontsize=13)
    ax.set_ylabel('NRCI', fontsize=13)
    ax.set_title('Fig 3: Weight = Dimension Correspondence', fontsize=15, fontweight='bold', pad=15)
    ax.legend(loc='upper right', fontsize=10)
    ax.grid(alpha=0.3)
    ax.set_ylim(0.4, 1.05)

    # Annotate key points
    for w, n in zip(cw_weights, cw_nrci):
        ax.annotate(f'w={w}\nNRCI={n:.4f}', xy=(w, n), xytext=(w+1.5, n-0.03),
                    fontsize=9, color=GREEN, arrowprops=dict(arrowstyle='->', color=GREEN, lw=0.8))

    plt.tight_layout()
    plt.savefig('fig3_nrci_weight.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("  ✓ fig3_nrci_weight.png")


def fig4_collision_physics():
    """Fig 4: Collision products — mass defect and forbidden zone."""
    # Octad x Octad collision products
    products = {0: 48, 2: 718, 4: 459}
    forbidden = {2: 718, 4: 459}
    allowed = {0: 48}

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

    # Left: Collision product distribution
    labels = ['0', '2', '4']
    vals = [48, 718, 459]
    colors_bar = [GREEN, RED, RED]
    ax1.bar(labels, vals, color=colors_bar, alpha=0.85, edgecolor='#30363d', linewidth=0.5)
    ax1.set_xlabel('Product Weight', fontsize=12)
    ax1.set_ylabel('Count', fontsize=12)
    ax1.set_title('Fig 4a: Octad × Octad Collision Products', fontsize=13, fontweight='bold', pad=10)

    legend_elements = [
        mpatches.Patch(facecolor=GREEN, label='Ground state (wt=0)'),
        mpatches.Patch(facecolor=RED, label='Forbidden zone (wt=2,4)'),
    ]
    ax1.legend(handles=legend_elements, fontsize=10)

    # Right: Mass defect distribution
    defects = list(range(12, 25))
    defect_counts = [3, 0, 60, 0, 305, 0, 552, 0, 279, 0, 25, 0, 1]
    ax2.bar(defects, defect_counts, color=ORANGE, alpha=0.85, edgecolor='#30363d', linewidth=0.5)
    ax2.set_xlabel('Mass Defect', fontsize=12)
    ax2.set_ylabel('Count', fontsize=12)
    ax2.set_title('Fig 4b: Mass Defect Distribution', fontsize=13, fontweight='bold', pad=10)
    ax2.axvline(x=12, color=YELLOW, linestyle='--', linewidth=1.5, alpha=0.7, label='Min defect = 12')
    ax2.legend(fontsize=10)

    plt.tight_layout()
    plt.savefig('fig4_collision.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("  ✓ fig4_collision.png")


def fig5_emc2():
    """Fig 5: E = MC² relationship."""
    # Data from the study
    populations = ['NOISE=0', 'Random', 'wt=8', 'wt=12', 'wt=16']
    E_vals = [5.12, 6.04, 4.12, 6.04, 7.96]
    M_vals = [12.00, 12.02, 8.00, 12.00, 16.00]
    C_val = 0.684  # global mean NRCI
    MC2_vals = [m * C_val**2 for m in M_vals]
    ratios = [e / mc2 for e, mc2 in zip(E_vals, MC2_vals)]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 5))

    # Left: E vs MC² scatter
    ax1.scatter(MC2_vals, E_vals, color=CYAN, s=120, zorder=5, edgecolors='white', linewidth=1.5)
    for i, pop in enumerate(populations):
        ax1.annotate(pop, xy=(MC2_vals[i], E_vals[i]), xytext=(MC2_vals[i]+0.15, E_vals[i]+0.1),
                    fontsize=9, color=CYAN)

    # Perfect fit line
    x_line = np.linspace(3, 8, 100)
    ax1.plot(x_line, x_line, '--', color=RED, alpha=0.5, label='E = MC² (perfect fit)')
    ax1.plot(x_line, x_line * 1.066, '--', color=YELLOW, alpha=0.5, label='E = MC²(1 + Y/4)')

    ax1.set_xlabel('MC²', fontsize=12)
    ax1.set_ylabel('E (Energy)', fontsize=12)
    ax1.set_title('Fig 5a: E vs MC²', fontsize=13, fontweight='bold', pad=10)
    ax1.legend(fontsize=9)
    ax1.grid(alpha=0.3)

    # Right: Ratio E/(MC²) by population
    colors_bar = [CYAN, BLUE, GREEN, GREEN, GREEN]
    ax2.bar(populations, ratios, color=colors_bar, alpha=0.85, edgecolor='#30363d', linewidth=0.5)
    ax2.axhline(y=1.0, color=RED, linestyle='--', linewidth=1.5, alpha=0.7, label='E = MC² (ratio = 1)')
    ax2.axhline(y=1.066, color=YELLOW, linestyle='--', linewidth=1.5, alpha=0.7, label='1 + Y/4 = 1.066')
    ax2.set_ylabel('Ratio E/(MC²)', fontsize=12)
    ax2.set_title('Fig 5b: E/(MC²) Ratio by Population', fontsize=13, fontweight='bold', pad=10)
    ax2.legend(fontsize=9)
    ax2.set_ylim(0.8, 1.2)

    plt.tight_layout()
    plt.savefig('fig5_emc2.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("  ✓ fig5_emc2.png")


def fig6_quadrant_symmetry():
    """Fig 6: Quadrant distribution — symmetry breaking."""
    quadrants = ['HHH', 'HHL', 'HLH', 'HLL', 'LHH', 'LHL', 'LLH', 'LLL']
    cw_counts = [972, 687, 687, 262, 687, 262, 262, 277]
    rand_counts = [1255, 742, 770, 414, 758, 430, 366, 265]

    # Normalize to fractions
    cw_total = sum(cw_counts)
    rand_total = sum(rand_counts)
    cw_frac = [c / cw_total for c in cw_counts]
    rand_frac = [r / rand_total for r in rand_counts]

    fig, ax = plt.subplots(figsize=(10, 6))

    x = np.arange(len(quadrants))
    width = 0.35

    bars1 = ax.bar(x - width/2, cw_frac, width, label='Codewords', color=GREEN, alpha=0.85, edgecolor='#30363d')
    bars2 = ax.bar(x + width/2, rand_frac, width, label='Random vectors', color=BLUE, alpha=0.85, edgecolor='#30363d')

    ax.set_xlabel('Quadrant (Block Sum Configuration)', fontsize=12)
    ax.set_ylabel('Fraction', fontsize=12)
    ax.set_title('Fig 6: Quadrant Distribution — Symmetry Breaking', fontsize=15, fontweight='bold', pad=15)
    ax.set_xticks(x)
    ax.set_xticklabels(quadrants)
    ax.legend(fontsize=11)
    ax.grid(axis='y', alpha=0.3)

    # Annotate over/under-represented
    ax.annotate('Over-represented\n(1.43×)', xy=(7, cw_frac[7]), xytext=(6.2, 0.09),
                fontsize=9, color=YELLOW, arrowprops=dict(arrowstyle='->', color=YELLOW))
    ax.annotate('Under-represented\n(0.74×)', xy=(3, cw_frac[3]), xytext=(3.8, 0.03),
                fontsize=9, color=RED, arrowprops=dict(arrowstyle='->', color=RED))

    plt.tight_layout()
    plt.savefig('fig6_quadrant.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("  ✓ fig6_quadrant.png")


def fig7_energy_field():
    """Fig 7: Energy field — syndrome weight distribution for random vectors."""
    # From the study: energy distribution for random vectors
    energies = list(range(13))
    counts = [3, 24, 68, 267, 588, 945, 1158, 941, 601, 306, 79, 19, 1]

    fig, ax = plt.subplots(figsize=(10, 5))

    ax.bar(energies, counts, color=PURPLE, alpha=0.85, edgecolor='#30363d', linewidth=0.5)
    ax.axvline(x=0, color=GREEN, linestyle='--', linewidth=2, alpha=0.7, label='Ground state (E=0)')
    ax.axvline(x=6, color=YELLOW, linestyle='--', linewidth=1.5, alpha=0.7, label='Mean energy (E≈6)')

    ax.set_xlabel('Energy (Syndrome Weight)', fontsize=12)
    ax.set_ylabel('Count (per 2000 samples)', fontsize=12)
    ax.set_title('Fig 7: Energy Field Distribution', fontsize=15, fontweight='bold', pad=15)
    ax.legend(fontsize=10)
    ax.grid(axis='y', alpha=0.3)

    plt.tight_layout()
    plt.savefig('fig7_energy_field.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("  ✓ fig7_energy_field.png")


def fig8_wall_of_isolation():
    """Fig 8: Wall of Isolation — distance distribution."""
    distances = list(range(9))
    counts = [2, 2, 12, 136, 549, 1539, 1846, 854, 60]

    fig, ax = plt.subplots(figsize=(10, 5))

    colors_bar = [GREEN if d == 0 else BLUE if d < 8 else RED for d in distances]
    ax.bar(distances, counts, color=colors_bar, alpha=0.85, edgecolor='#30363d', linewidth=0.5)
    ax.axvline(x=7.5, color=RED, linestyle='--', linewidth=2, alpha=0.7, label='Wall of Isolation (d=8)')

    ax.set_xlabel('Hamming Distance to Nearest Codeword', fontsize=12)
    ax.set_ylabel('Count (per 5000 samples)', fontsize=12)
    ax.set_title('Fig 8: Wall of Isolation — Distance Distribution', fontsize=15, fontweight='bold', pad=15)
    ax.legend(fontsize=10)
    ax.grid(axis='y', alpha=0.3)

    # Annotate
    ax.annotate('Most vectors\nlive here', xy=(5.5, 1700), fontsize=10, color=BLUE, ha='center')
    ax.annotate('Wall', xy=(8, 100), fontsize=10, color=RED, ha='center')

    plt.tight_layout()
    plt.savefig('fig8_wall.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("  ✓ fig8_wall.png")


def fig9_golay_ladder():
    """Fig 9: Golay ladder — DHC status and AND closure by dimension."""
    dims = [4, 8, 12, 24]
    codes = ['[4,2,2]', '[8,4,4]', '[12,6,6]', '[24,12,8]']
    and_closure = [1.000, 0.077, 0.008, 0.038]
    dhc = ['TRUE', 'TRUE', '?', 'FALSE']

    fig, ax = plt.subplots(figsize=(10, 5))

    x = np.arange(len(dims))
    colors_bar = [GREEN if d == 'TRUE' else YELLOW if d == '?' else RED for d in dhc]
    bars = ax.bar(x, and_closure, color=colors_bar, alpha=0.85, edgecolor='#30363d', linewidth=0.5, width=0.5)

    ax.set_xticks(x)
    ax.set_xticklabels([f'{c}\n{d}D' for c, d in zip(codes, dims)], fontsize=11)
    ax.set_ylabel('AND Closure Rate', fontsize=12)
    ax.set_title('Fig 9: The Golay Ladder — AND Closure by Dimension', fontsize=15, fontweight='bold', pad=15)
    ax.set_ylim(-0.05, 1.15)
    ax.grid(axis='y', alpha=0.3)

    # DHC labels
    for i, (bar, d) in enumerate(zip(bars, dhc)):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.03,
                f'DHC={d}', ha='center', fontsize=10, fontweight='bold',
                color=GREEN if d == 'TRUE' else YELLOW if d == '?' else RED)

    plt.tight_layout()
    plt.savefig('fig9_golay_ladder.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("  ✓ fig9_golay_ladder.png")


def fig10_complete_mapping():
    """Fig 10: Summary — the complete mapping as a diagram."""
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 10)
    ax.axis('off')

    # Title
    ax.text(6, 9.5, 'Literal Data Physics — The Complete Mapping', fontsize=16,
            fontweight='bold', ha='center', color=CYAN)

    # Boxes
    boxes = [
        (1, 7.5, 4, 1.2, 'DATA', 'Vector ∈ GF(2)²⁴\n24 bits', BLUE),
        (7, 7.5, 4, 1.2, 'PHYSICS', 'Physical State\nMass, Charge, Energy', GREEN),
        (1, 5.5, 4, 1.2, 'OPERATIONS', 'XOR → Transfer\nAND → Collision', ORANGE),
        (7, 5.5, 4, 1.2, 'LAWS', 'Conservation\nForbidden Zone', PURPLE),
        (1, 3.5, 4, 1.2, 'STRUCTURE', 'Codewords → Ground States\nd=8 → Wall of Isolation', CYAN),
        (7, 3.5, 4, 1.2, 'FIELDS', 'Energy, Gradient\nAttraction, Coherence', YELLOW),
        (4, 1.5, 4, 1.2, 'E ≈ MC²', 'E = Energy  M = Mass\nC = NRCI  c = 24 (dimension)', RED),
    ]

    for x, y, w, h, title, text, color in boxes:
        rect = plt.Rectangle((x, y), w, h, linewidth=2, edgecolor=color,
                             facecolor=color, alpha=0.15, zorder=2)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h - 0.25, title, fontsize=12, fontweight='bold',
                ha='center', va='top', color=color, zorder=3)
        ax.text(x + w/2, y + h/2 - 0.15, text, fontsize=9, ha='center', va='center',
                color='#c9d1d9', zorder=3)

    # Arrows
    arrow_style = dict(arrowstyle='->', color='#8b949e', lw=1.5)
    ax.annotate('', xy=(7, 8.1), xytext=(5, 8.1), arrowprops=arrow_style)
    ax.annotate('', xy=(7, 6.1), xytext=(5, 6.1), arrowprops=arrow_style)
    ax.annotate('', xy=(7, 4.1), xytext=(5, 4.1), arrowprops=arrow_style)
    ax.annotate('', xy=(4, 2.7), xytext=(3, 3.5), arrowprops=arrow_style)
    ax.annotate('', xy=(8, 2.7), xytext=(9, 3.5), arrowprops=arrow_style)

    # Status
    ax.text(6, 0.7, 'Verified: 8/8 claims | Exhaustive search: 2²⁴ vectors | Phase transition: 12–14D',
            fontsize=9, ha='center', color='#8b949e')

    plt.savefig('fig10_mapping.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("  ✓ fig10_mapping.png")


if __name__ == '__main__':
    print("\nGenerating figures for LDP paper...\n")
    fig1_phase_transition()
    fig2_weight_distribution()
    fig3_nrci_by_weight()
    fig4_collision_physics()
    fig5_emc2()
    fig6_quadrant_symmetry()
    fig7_energy_field()
    fig8_wall_of_isolation()
    fig9_golay_ladder()
    fig10_complete_mapping()
    print("\nAll figures generated.")
