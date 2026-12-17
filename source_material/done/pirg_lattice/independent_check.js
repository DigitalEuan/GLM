// Independent second-language check (BigInt): exact round-trip and bounded reconstruction.

function gcd(a, b) {
  a = a < 0n ? -a : a;
  b = b < 0n ? -b : b;
  while (b !== 0n) [a, b] = [b, a % b];
  return a;
}

function modInv(a, m) {
  let oldR = ((a % m) + m) % m;
  let r = m;
  let oldS = 1n;
  let s = 0n;
  while (r !== 0n) {
    const q = oldR / r;
    [oldR, r] = [r, oldR - q * r];
    [oldS, s] = [s, oldS - q * s];
  }
  if (oldR !== 1n) throw new Error(`no modular inverse for ${a} mod ${m}`);
  return ((oldS % m) + m) % m;
}

function reducePair(n, d) {
  if (d <= 0n) throw new Error("denominator must be positive");
  const g = gcd(n, d);
  return [n / g, d / g];
}

function congruentNumerator(n, d, residue, modulus) {
  return ((n - residue * d) % modulus + modulus) % modulus === 0n;
}

// Bounded reconstruction witness. This intentionally uses a simple independent
// search rather than copying the Python continued-fraction implementation.
function reconstruct(residue, modulus, heightBound) {
  for (let d = 1n; d <= heightBound; d++) {
    for (let n = -heightBound; n <= heightBound; n++) {
      if (gcd(n, d) !== 1n) continue;
      if (congruentNumerator(n, d, residue, modulus)) return reducePair(n, d);
    }
  }
  return null;
}

function assert(condition, message) {
  if (!condition) throw new Error(message);
}

const n = 1n;
const d = 3n;
const [roundTripNumerator, roundTripDenominator] = reducePair(n * d, d);
const roundTripOK = roundTripNumerator === n && roundTripDenominator === 1n;
console.log("exact rational round-trip (1/3)*3 = 1:", roundTripOK);
assert(roundTripOK, "exact rational round-trip failed");

const modulus = 65537n;
const residue = (n * modInv(d, modulus)) % modulus;
const reconstructed = reconstruct(residue, modulus, 181n);
console.log(
  "reconstruct(1/3 mod 65537) =",
  reconstructed ? `${reconstructed[0]}/${reconstructed[1]}` : "null",
);
assert(
  reconstructed !== null && reconstructed[0] === 1n && reconstructed[1] === 3n,
  "bounded rational reconstruction failed",
);

console.log("independent BigInt checks: PASS");
