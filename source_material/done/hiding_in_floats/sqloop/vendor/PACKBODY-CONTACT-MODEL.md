# 132 — The contact model (PackBody)

A model-and-instrument note. It moves no row: `submission.csv` and root `WHITEBOARD.md` are
untouched. The code is `scripts/packbody_plugin.py`.

## 0. What the model is, and what it is not

It is a way to turn one jammed packing into equations, solve them to hundreds of digits, attach an
exact rational certificate, and often recover the algebraic number behind the side.

It is **not** a formula for s(n), and nothing here proves that any packing is optimal.

| claim | status |
|---|---|
| `s(n) ≤ q` for the rational `q` in a certificate | **proved** (exact `Fraction` separating-axis test) |
| the solved side `L` of the contact system | numerical, to the working precision; the certificate sits about 1e-48 above it at 60 digits |
| first-order stationarity (non-negative multipliers) | checked in **double precision**, for one choice of separating faces |
| local optimality | **not proved** (the condition above is necessary, not sufficient) |
| global optimality | **nothing** |
| the polynomial for `L` | **identified** numerically (PSLQ), not proved |

## 1. Variables

For square `i`: centre `(x_i, y_i)` and `t_i = tan(θ_i/2)`. Then

    c_i = (1 − t_i²) / (1 + t_i²),    s_i = 2 t_i / (1 + t_i²)

are rational in `t_i`, and corner `k` is

    p_ik = ( x_i + (a_k c_i − b_k s_i)/2 ,  y_i + (a_k s_i + b_k c_i)/2 ),
    (a_k, b_k) ∈ {(1,1), (−1,1), (−1,−1), (1,−1)}.

By the 90° symmetry of a square, `θ_i` may be kept in `(−45°, 45°]`.

## 2. The problem

Minimise `L` over `(x, y, t, L)` subject to

* **walls:** both coordinates of every `p_ik` lie in `[0, L]`;
* **non-overlap:** for every pair `{i, j}` there is an owner `A ∈ {i, j}`, the other square `B`,
  and one of the four outward normals `m_Af` of `A`, with

      m_Af · (p_Bk − p_A) ≥ 1/2      for all four k.

The second line is the separating-axis theorem for two unit squares: eight alternatives per pair.

Fixing one alternative for every pair (a *branch* σ) leaves a smooth polynomial program `P_σ`.
The full problem is the minimum over all branches, up to `8^(n(n−1)/2)` of them.

Two consequences. The feasible set is semialgebraic and defined over the rationals, and the minimum
is attained on a compact set, so **every s(n) is a real algebraic number**. And real quantifier
elimination would decide it in principle, at a cost that rules it out for any interesting n. The
hardness is in choosing σ. Search chooses σ; algebra then finishes the job.

## 3. The contact system

At a jammed packing a set `E` of constraints holds with equality:

    g_E(v) = 0,        v = (x, y, t, L).

After multiplying a wall equation by `2(1 + t_i²)` and a contact equation by
`2(1 + t_A²)(1 + t_B²)`, every equation is a polynomial with integer coefficients.

Contacts alone are often not enough. Stationarity is also needed:

    e_L − J_E(v)ᵀ λ = 0,        λ ≥ 0,

where `J_E` is the Jacobian of `g_E` and `e_L` is the unit vector on the `L` coordinate.

**Why, on n = 5.** Four axis squares sit in the corners and a fifth sits in the middle at angle α,
touching all four. Every contact stays tight for a whole family of α, with

    L(α) = 2 + 1 / (cos α + sin α).

The contact equations cannot pick α. `dL/dα = 0` does: α = 45°, `L = 2 + √2/2`. An earlier version
of this solver used contacts only and returned a side that was wrong near the 13th decimal.

## 4. Solving it

1. Squeeze a pose until it is jammed (section 6).
2. Read `E` off the floats under a tolerance; for each near pair keep the best separating face.
3. Newton on the `(g, e_L − Jᵀλ)` system. Each step solves, in least squares,

       [ J     0  ] [δv]     [ −g          ]
       [ −H   −Jᵀ ] [δλ]  =  [ −(e_L − Jᵀλ) ],      H = Σ λ_k ∇²g_k.

   Residuals are evaluated in `Decimal` at high precision; the correction comes from a double
   precision Jacobian (iterative refinement). Least squares absorbs the null directions of free
   squares.
4. If the solution violates an inequality outside `E`, add it and solve again. If Newton stalls,
   try another tolerance. If all fail, report failure.
5. Round to rationals, inflate the centres very slightly, and run the exact test. Separately, look
   for `λ ≥ 0` by non-negative least squares.

Free squares make the solution set non-isolated, which is why the rank below is usually smaller
than the number of unknowns. `L` is still what the system converges to.

## 5. Two exact inequalities that move results between n

* **Removal:** deleting a square keeps the side, so `s(n−1) ≤ s(n)`.
* **L-strip:** adding a unit strip on two sides of a packing of side `S` makes room for
  `2⌊S⌋ + 1` more squares at side `S + 1`.

The plugin applies both to certificates and re-verifies each derived one.

## 6. Where the poses come from

These parts are floating point and only propose.

* **Overlap energy** at a fixed side: squared wall violations plus, for each pair, the minimum over
  the eight faces of `Σ_k max(0, 1/2 − m·(p_Bk − p_A))²`. It is zero exactly on legal packings.
  Minimised by L-BFGS inside basin hopping.
* **Squeeze:** linearise the current branch, solve a linear program for the step in `(x, y, θ, L)`
  that lowers `L` most inside a trust region, restore legality by scaling the centres apart, and
  keep the step only if the legal side went down. The program's dual values act as contact forces.
* **Choice of moves:** a bandit scores which starts and which moves have paid off, over a memory of
  the best packings.

## 7. Measured on the delivered table

Input: the table at commit `35f8e74`, all rows with n ≤ 100 whose side beats `⌈√n⌉`. Command:

    python3 scripts/packbody_plugin.py model --n <rows> --poly 8

**The system closed and passed the first-order check on all 37 rows**, and all 37 received an exact
certificate, 1.7e-48 to 9.0e-48 above the model value in the 60-digit run (closer in the
330-digit run used for polynomials). Every solved side is below the table side, by 1.3e-9 to
9.0e-9; that is under the 1e-8 promotion floor, so none of it is claimed as a gain.

Against `workspace/catalogue/frontier.json`, the solved sides agree to the catalogue's printed
precision on 36 rows. On n = 17 the solved side is lower than the catalogue value by 1.0e-22.

| n | solved side L (truncated) | closed form / polynomial | equations | rank / unknowns |
|---|---|---|---|---|
| 5 | 2.707106781186547524400844 | 2 + √2/2 | 20 | 15 / 16 |
| 10 | 3.707106781186547524400844 | 3 + √2/2 | 34 | 23 / 25 |
| 11 | 3.877083590022814177307897 | root of degree 8 (below) | 42 | 34 / 34 |
| 17 | 4.675530093604550951634111 | degree 18 (separate run, below) | 58 | 49 / 52 |
| 18 | 4.822875655532295295250807 | (7 + √7)/2 | 51 | 39 / 49 |
| 19 | 4.885618083164126731735584 | 3 + 4√2/3 | 50 | 38 / 46 |
| 26 | 5.621320343559642573202533 | 7/2 + 3√2/2 | 111 | 72 / 76 |
| 27 | 5.707106781186547524400844 | 5 + √2/2 | 130 | 71 / 76 |
| 28 | 5.824444616674059296958628 | root of degree 6 (below) | 132 | 85 / 85 |
| 29 | 5.933833462676929189689460 | none found to degree 8 | 100 | 80 / 88 |
| 37 | 6.598619609244360116178370 | root of degree 8 (below) | 114 | 72 / 91 |
| 38 | 6.707106781186547524400844 | 6 + √2/2 | 185 | 99 / 106 |
| 39 | 6.810722083068648851697779 | root of degree 5 (below) | 64 | 55 / 82 |
| 40 | 6.828427124746190097603377 | 4 + 2√2 | 191 | 120 / 121 |
| 41 | 6.926693094468802231581078 | none found to degree 8 | 175 | 111 / 115 |
| 50 | 7.571428571428571428571428 | 53/7 | 210 | 133 / 142 |
| 51 | 7.690355937288491748002814 | (16 + 5√2)/3 | 252 | 144 / 148 |
| 52 | 7.707106781186547524400844 | 7 + √2/2 | 290 | 143 / 151 |
| 53 | 7.822875655532295295250807 | (13 + √7)/2 | 303 | 132 / 151 |
| 54 | 7.846667192843489782943314 | root of degree 4 (below) | 284 | 158 / 160 |
| 55 | 7.945771007503912978958009 | none found to degree 8 | 245 | 150 / 157 |
| 65 | 8.535533905932737622004221 | 5 + 5√2/2 | 338 | 193 / 196 |
| 66 | 8.656854249492380195206754 | 3 + 4√2 | 82 | 69 / 100 |
| 67 | 8.707106781186547524400844 | 8 + √2/2 | 398 | 192 / 196 |
| 68 | 8.798795237218283902576680 | none found to degree 8 | 286 | 194 / 202 |
| 69 | 8.827194655729738914931469 | none found to degree 8 | 388 | 201 / 205 |
| 70 | 8.880960371555579594696691 | root of degree 5 (below) | 292 | 181 / 199 |
| 71 | 8.944071557570315506565203 | none found to degree 8 | 332 | 203 / 208 |
| 82 | 9.535533905932737622004221 | 6 + 5√2/2 | 462 | 235 / 247 |
| 83 | 9.634757648631082029260083 | none found to degree 8 | 195 | 177 / 238 |
| 84 | 9.697934799014921307066840 | none found to degree 8 | 330 | 216 / 232 |
| 85 | 9.742640687119285146405066 | 11/2 + 3√2 | 481 | 242 / 247 |
| 86 | 9.820535407496742209873072 | none found to degree 8 | 369 | 177 / 217 |
| 87 | 9.838815269948262260266093 | none found to degree 8 | 237 | 157 / 199 |
| 88 | 9.882451030481246819328457 | root of degree 7 (below) | 461 | 253 / 259 |
| 89 | 9.949747468305832670805910 | 5 + 7√2/2 | 680 | 250 / 262 |
| 90 | 9.994038766582870551562992 | none found to degree 8 | 390 | 256 / 271 |

The radical forms agree with the solved values to at least 75 digits. They are identifications.

### Polynomials of degree 4 and above

Coefficients from the highest power down.

| n | coefficients |
|---|---|
| 11 | 1, -20, 178, -842, 1923, -496, -6754, 12420, -6865 |
| 28 | 1, -24, 212, -812, 1025, 882, -1615 |
| 37 | 36, -2496, 59768, -733760, 5289248, -23462672, 63458276, -96673872, 64068561 |
| 39 | 9, -171, 999, -1959, 1636, 166 |
| 54 | 4, -112, 1164, -5304, 8897 |
| 70 | 89, -3225, 46044, -322984, 1110284, -1492988 |
| 88 | 1, -50, 934, -7232, 3189, 301350, -1756847, 3164362 |

**n = 17, degree 18** (`--n 17 --poly 18`):

    4775, -190430, 3501307, -39318012,
    300416928, -1640654808, 6502333062, -18310153596,
    32970034584, -18522084588, -93528282146, 350268230564,
    -662986732745, 808819596154, -660388959899, 358189195800,
    -126167814419, 26662976550, -2631254953

All 19 coefficients match the polynomial already carried in `workspace/svgs/square-17.svg`, which
this solver did not read: it started from the table pose.

**n = 29:** no integer polynomial found up to degree 20 with coefficients up to 1e14 at 330 digits.
That bounds this search only. For the other rows marked "none found", the search stopped at degree 8.

## 8. What would turn identifications into proofs

For a row with a quadratic form, build the pose with its coordinates and `t_i` in that quadratic
field and judge it with this repository's exact field arithmetic. That would prove the upper bound
at the exact radical value. For higher degree the same needs arithmetic in the number field of the
polynomial, plus a proof that the contact system has a solution there. Neither is done here.
Lower bounds are a separate problem which this model does not touch.

## 9. Discipline

`DIRECTORS-NOTE` section 1 allows floating point only in discovery instruments. The search, the
squeeze, the Newton corrections and the multiplier check are such instruments, and the search also
uses seeded pseudo-random streams. The verdict on a certificate is `Fraction` arithmetic alone.
The plugin is not part of `glm_wheels.py --audit`, and it would not pass a float audit as a whole.

## 10. Running it

Put `packbody_plugin.py` in `scripts/`. It needs `numpy`, `scipy` and a C++17 compiler;
`model --poly` also needs `mpmath`. It was tested on Linux.

    python3 scripts/packbody_plugin.py selftest                        # 8 controls
    python3 scripts/packbody_plugin.py full                            # selftest, polish, stage
    python3 scripts/packbody_plugin.py promote                         # dry run
    python3 scripts/packbody_plugin.py promote --write --update-constants
    python3 scripts/packbody_plugin.py evolve --n 40-41 --minutes 60   # search chosen rows
    python3 scripts/packbody_plugin.py model --n 5,11,17 --poly 18

* Everything is written under `workspace/push/packbody/`. Only `promote --write` changes
  `submission.csv` and `table.json`, after a backup there; if the score or provenance check refuses,
  all files are restored.
* `--update-constants` also edits the recorded score in `sqscore.py`, `record_guard.py` and
  `synthesis_census.py` (and the beat count in `sqscore.py`).
* No document is edited. After a promotion `record_guard.py` fails until the lines that quote the
  old total are updated or tagged historical; the command then exits with status 2.
* `polish` resumes. A row that hit its time cap (`--seconds`, default 600) is run again, from its
  saved certificate, when a longer cap is given.
