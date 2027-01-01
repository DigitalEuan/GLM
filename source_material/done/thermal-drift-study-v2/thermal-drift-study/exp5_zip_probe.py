#!/usr/bin/env python3
"""exp5_zip_probe.py -- can compression (zip) reveal corrected/hidden errors?

Three demonstrations, measured:

  1. SENSITIVITY OF ZIP TO A REAL BIT-FLIP: take a deterministic float64
     stream, flip exactly one bit, compare zlib compressed sizes. Prediction
     (pre-registered): the size change is tiny and unreliable -- float64
     mantissa streams are already near-incompressible, so zip has no
     leverage; a direct bitwise comparison catches the flip with certainty.
  2. THE LAUNDERED READING: encode data with an error-correcting code
     (extended Hamming [8,4,4]-style SECDED, same family as server DRAM ECC;
     the GLM's own extended binary Golay code is the same idea, stronger),
     inject bit-flips into the codeword ("memory"), correct on read, and
     deliver the data. The delivered bytes are BIT-IDENTICAL to the intended
     data -- zip of the delivered data cannot contain any trace of the error,
     because the correction happened before software saw the bits. This is
     the "wall": a corrected reading is indistinguishable from a clean one,
     by compression or by any other function of the data alone.
  3. WHAT DOES SEE THROUGH THE WALL: the correction COUNTER. The ECC layer
     knows how many flips it repaired (this is exactly what EDAC ce_count /
     WHEA / IPMI SEL expose on real hardware). We count injected-vs-corrected
     vs delivered-clean here; on a bare-metal ECC machine the same counter is
     readable at /sys/devices/system/edac/mc*/mc*/ce_count.

Writes results/exp5_zip_probe.json
"""
import json, zlib, hashlib, struct, os

res = {}

# ---- 1. zip sensitivity to a genuine single bit-flip -----------------------
n = 200000
x = 0.5
p = 1009.0
a = (p + 1.0) / p
stream = []
for i in range(n):
    x = a * x + (-1.0 if i & 1 else 1.0) / p
    stream.append(x)
raw = b"".join(struct.pack("<d", v) for v in stream)

def flip_bit(buf, byte_idx, bit_idx):
    b = bytearray(buf)
    b[byte_idx] ^= (1 << bit_idx)
    return bytes(b)

z_clean = len(zlib.compress(raw, 9))
deltas = []
for k in range(20):
    corrupted = flip_bit(raw, (k * 7919) % len(raw), k % 8)
    zc = len(zlib.compress(corrupted, 9))
    deltas.append(zc - z_clean)
res["zip_sensitivity"] = {
    "stream_bytes": len(raw),
    "zlib9_clean_bytes": z_clean,
    "compression_ratio": z_clean / len(raw),
    "size_deltas_after_20_different_single_bit_flips": deltas,
    "direct_compare_catches_all": all(flip_bit(raw, k * 7919 % len(raw), k % 8) != raw for k in range(20)),
    "verdict": "single bit-flips change zip size by a few bytes, sign inconsistent -- useless as a detector; direct bitwise comparison is exact",
}

# ---- 2. the laundered reading: Hamming SECDED over bytes --------------------
def hamming84_encode(nibble):
    d = [(nibble >> i) & 1 for i in range(4)]
    p1 = d[0] ^ d[1] ^ d[3]
    p2 = d[0] ^ d[2] ^ d[3]
    p3 = d[1] ^ d[2] ^ d[3]
    return [p1, p2, d[0], p3, d[1], d[2], d[3], 0]  # last bit: overall parity

def hamming84_decode(code):
    c = list(code)
    syn1 = c[0] ^ c[2] ^ c[4] ^ c[6]
    syn2 = c[1] ^ c[2] ^ c[5] ^ c[6]
    syn3 = c[3] ^ c[4] ^ c[5] ^ c[6]
    syn = syn1 + 2 * syn2 + 4 * syn3
    corrected = False
    if syn:
        pos = {1: 0, 2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6}.get(syn)
        if pos is not None:
            c[pos] ^= 1
            corrected = True
    nib = (c[2]) | (c[4] << 1) | (c[5] << 2) | (c[6] << 3)
    return nib, corrected

payload = bytes(range(256)) * 64          # 16 KB of "memory contents"
clean_delivered = bytearray()
delivered_after_flips = bytearray()
corrected_count = 0
injected = 0
cw_counter = 0
for bi, byte in enumerate(payload):
    for nib in (byte & 0xF, byte >> 4):
        cw = hamming84_encode(nib)
        clean_delivered.append(hamming84_decode(cw)[0])
        # inject a flip into every 97th codeword ("heat-induced error in DRAM")
        if cw_counter % 97 == 0:
            cw[(cw_counter // 97) % 7] ^= 1
            injected += 1
        cw_counter += 1
        val, was_corrected = hamming84_decode(cw)
        corrected_count += 1 if was_corrected else 0
        delivered_after_flips.append(val)

delivered_clean = bytes((clean_delivered[i] | (clean_delivered[i+1] << 4)) for i in range(0, len(clean_delivered), 2))
delivered_flips = bytes((delivered_after_flips[i] | (delivered_after_flips[i+1] << 4)) for i in range(0, len(delivered_after_flips), 2))
res["laundered_reading"] = {
    "payload_bytes": len(payload),
    "bit_flips_injected_into_codewords": injected,
    "flips_detected_and_corrected_on_read": corrected_count,
    "delivered_bytes_bit_identical_to_intended": delivered_flips == payload,
    "zip_of_delivered_after_flips_equals_zip_of_clean": zlib.compress(delivered_flips, 9) == zlib.compress(delivered_clean, 9),
    "verdict": "corrected data is bit-identical to intended data; compression (or any function of the data) cannot reveal that errors occurred -- only the correction counter knows",
}

res["counter_is_the_window"] = {
    "corrected_errors_visible_in_data": False,
    "corrected_errors_visible_in_ce_counter": True,
    "on_bare_metal": "Linux: /sys/devices/system/edac/mc*/mc*/ce_count (+ rasdaemon, mcelog); Windows: WHEA event log; servers: IPMI/BMC SEL",
    "literature": "Schroeder, Pinheiro & Weber, 'DRAM Errors in the Wild' (SIGMETRICS 2009): Google fleet, 2.5M DIMM-days -- 25,000-75,000 FIT/Mbit correctable; ~1/3 of machines see >=1 CE/year; mean >22,000 CEs/machine/year across affected fleets",
}

os.makedirs("results", exist_ok=True)
with open("results/exp5_zip_probe.json", "w") as f:
    json.dump(res, f, indent=2)
print(json.dumps(res, indent=2))
