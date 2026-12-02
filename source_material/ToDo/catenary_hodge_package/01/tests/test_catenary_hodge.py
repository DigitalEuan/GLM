"""Test suite for the Catenary-Hodge package.

Validates:
  * UBP constants are exact Fractions with correct identities
  * Golay [24,12,8] code invariants (weight enumerator, self-duality, Push 9 alignment)
  * Ladder engines ([4,2,2], [8,4,4], [12,6,6], [14,7,*], [24,12,8])
  * Module outputs (smoke tests for Modules 1-5 + capstone)

Run with: `pytest tests/ -v`
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from fractions import Fraction


def test_ubp_constants():
    """UBP constants are exact Fractions with correct identities."""
    from catenary_hodge.engines.adapter import self_test
    results = self_test()
    for name, ok in results.items():
        assert ok, f"UBP constant check failed: {name}"


def test_golay_code_invariants():
    """Golay [24,12,8] weight enumerator and self-duality."""
    from catenary_hodge.engines.adapter import get_golay, weight_enumerator, is_self_dual, all_codewords_zero_syndrome
    g = get_golay()
    assert len(g.get_all_codewords()) == 4096
    assert len(g.get_octads()) == 759
    we = weight_enumerator(g)
    assert we == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}, f"Wrong weight enumerator: {we}"
    assert is_self_dual(g), "Golay code is not self-dual"
    assert all_codewords_zero_syndrome(g), "Not all codewords have zero syndrome (Push 9 bug)"


def test_push9_alignment_fixed():
    """Push 9 alignment bug is fixed: all 4096 codewords yield E=0."""
    from catenary_hodge.engines.adapter import get_golay
    g = get_golay()
    cws = g.get_all_codewords()
    zero_count = sum(1 for c in cws if g.syndrome_weight(c) == 0)
    assert zero_count == 4096, f"Only {zero_count}/4096 codewords have zero syndrome"


def test_ladder_4_2_2():
    """[4,2,2] trivial self-dual code."""
    from catenary_hodge.engines.ladder import get_code_4_2_2
    c = get_code_4_2_2()
    assert c["weight_enumerator"] == {0: 1, 2: 2, 4: 1}
    assert len(c["codewords"]) == 4


def test_ladder_8_4_4():
    """[8,4,4] extended Hamming code."""
    from catenary_hodge.engines.ladder import get_code_8_4_4
    c = get_code_8_4_4()
    assert c["weight_enumerator"] == {0: 1, 4: 14, 8: 1}
    assert len(c["codewords"]) == 16


def test_ladder_12_6_6_ternary():
    """[12,6,6] ternary Golay code over GF(3)."""
    from catenary_hodge.engines.ladder import get_code_12_6_6
    c = get_code_12_6_6()
    assert c["weight_enumerator"] == {0: 1, 6: 264, 9: 440, 12: 24}
    assert len(c["codewords"]) == 729


def test_ladder_14_7():
    """[14,7,*] truncated Golay (d reported honestly)."""
    from catenary_hodge.engines.ladder import get_code_14_7_4
    c = get_code_14_7_4()
    assert len(c["codewords"]) == 128
    assert c["d"] >= 2  # naive truncation gives d=2 (finding)


def test_ladder_24_12_8():
    """[24,12,8] extended binary Golay."""
    from catenary_hodge.engines.ladder import get_code_24_12_8
    c = get_code_24_12_8()
    assert c["weight_enumerator"] == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
    assert len(c["codewords"]) == 4096


def test_nrci_octad_value():
    """NRCI of canonical octad = 0.762346 (LDP paper verified value)."""
    from catenary_hodge.engines.adapter import get_golay, get_leech
    g = get_golay()
    l = get_leech()
    oc = g.get_octads()[0]
    nrci = float(l.calculate_nrci(list(map(int, oc))))
    assert abs(nrci - 0.762346) < 1e-5


def test_d_squared_zero_axiom():
    """d^2=0 axiom: H*G^T = 0 (mod 2)."""
    from catenary_hodge.capstone.master_system import verify_d_squared_zero
    d2 = verify_d_squared_zero()
    assert d2["H_GT_zero_mod2"], "H*G^T != 0 (mod 2)"
    assert d2["all_codewords_zero_syndrome"], "Some codeword has nonzero syndrome"
    assert d2["steiner_intersection_subset_of_0248"], "Octad intersections outside {0,2,4,8}"


def test_module1_runs():
    """Module 1 produces a result with the expected ladder rows."""
    from catenary_hodge.modules.module1_catenary_profile_ladder import run
    result = run(n_proj_samples=5, n_closure_samples=20)
    assert "ladder_rows" in result
    assert len(result["ladder_rows"]) == 5
    assert "n_c" in result
    # n_c from beta_proj slope should be in [10, 16]
    assert 10.0 <= result["n_c"]["from_beta_proj"] <= 16.0


def test_module2_runs():
    """Module 2 enumerates 262,144 NOISE=0 vectors."""
    from catenary_hodge.modules.module2_ghost_state_renormalization import run
    result = run(max_ghosts_radius=500, max_ghosts_orbit=50, max_ghosts_octads=500)
    assert result["noise_zero_count"] == 262144
    # LDP identity-MOG alignment gives 128 codewords at NOISE=0
    assert result["codewords_in_noise_zero"] == 128
    # Ghosts = 262144 - 128 = 262016
    assert result["ghost_count"] == 262016


def test_module3_runs():
    """Module 3 Z_4 Gray map round-trip and closure rates."""
    from catenary_hodge.modules.module3_z4_quaternary_projection import run
    result = run(n_samples=50)
    assert result["gray_round_trip_ok"]
    assert 0.0 < result["gf2_and_closure"] <= 1.0
    assert 0.0 < result["z4_additive_closure"] <= 1.0
    assert result["unique_projections"] > 100  # ~111 expected


def test_module4_runs():
    """Module 4: Push 9 alignment fixed (4096/4096 at E=0)."""
    from catenary_hodge.modules.module4_relativistic_dispersion_audit import run
    result = run(n_random=500, bsc_n_points=11)
    assert result["push9_alignment_ok"]
    assert result["zero_energy_codewords"] == 4096
    # R^2 should be very small (dispersion ansatz falsified — honest negative result)
    assert abs(result["dispersion_fit"]["r_squared_E2_vs_RHS"]) < 0.05


def test_module5_runs():
    """Module 5: Ternary Golay weight histogram matches reference."""
    from catenary_hodge.modules.module5_leech_harmonic_projection import ternary_binary_bridge
    bridge = ternary_binary_bridge()
    assert bridge["ternary_we"] == {0: 1, 6: 264, 9: 440, 12: 24}


def test_capstone_master_system():
    """Capstone: 3-axis master system has correct dimensions."""
    from catenary_hodge.capstone.master_system import build_master_system
    s = build_master_system()
    assert len(s["axis_1_form_degree"]) == 4
    assert len(s["axis_2_projection_kernels"]) == 4
    assert len(s["axis_3_substrate_hierarchy"]) == 5
    assert len(s["rosetta_stone"]) == 5
    assert s["d_squared_zero_axiom"]["d_squared_zero_axiom_holds"]


def test_y_reciprocity_exact():
    """Y * Y_INV = 1 exactly in Fraction arithmetic."""
    from catenary_hodge.engines.adapter import get_pp
    pp = get_pp()
    product = pp.Y * pp.Y_INV
    assert product == Fraction(1, 1), f"Y*Y_INV = {product}, expected 1"


def test_L_eq_w_over_13_exact():
    """L = w/13 exactly in Fraction arithmetic."""
    from catenary_hodge.engines.adapter import get_pp
    pp = get_pp()
    assert pp.L == pp.wobble / 13


if __name__ == "__main__":
    import subprocess
    subprocess.run(["pytest", __file__, "-v"])
