# UBP × CritPt Sovereignty Run — Summary

- Problems         : **70**
- Phase-Locked     : **48**  (NRCI ≥ 7/10)
- ALU/Bridge-sourced answers: **68**
- Typed defaults   : **2**

## Method distribution

- `Lattice-Snap` : 39
- `Symbolic-construction` : 27
- `typed_default` : 2
- `PhysicsALU.photon_energy` : 1
- `PhysicsALU.compton_wavelength` : 1

## Per-problem

| # | ID | arity | lattice | NRCI | method | exprs |
|---|----|-------|---------|------|--------|-------|
| 1 | Challenge_1_main | 1 | Octad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `[float(2)]` |
| 2 | Challenge_10_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `3.0` |
| 3 | Challenge_11_main | 2 | Dodecad | 403444893430547524070884368918423718209681608902836667575630/529214943424193212713164429654199740969412272217383116120321 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(4) * Delta + sp.In, (sp.Integer(4) * Delta + sp.In` |
| 4 | Challenge_12_main | 1 | Dodecad | 201722446715273762035442184459211859104840804451418333787815/327492496708919450677722245194987881864571467765964782332506 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(2) * t + sp.Intege` |
| 5 | Challenge_13_main | 1 | Octad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `(1,)` |
| 6 | Challenge_14_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0` |
| 7 | Challenge_15_main | 1 | Octad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(2) * N + sp.Intege` |
| 8 | Challenge_16_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `2.0` |
| 9 | Challenge_17_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0` |
| 10 | Challenge_18_main | 2 | Dodecad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(1) * k + sp.Intege, (sp.Integer(1) * k + sp.Intege` |
| 11 | Challenge_19_main | 1 | Dodecad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(2) * r_1 + sp.Inte` |
| 12 | Challenge_2_main | 3 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `sp.sympify('1'), 1.0, 1.0` |
| 13 | Challenge_20_main | 2 | Octad | 0/1 | `typed_default (no ALU route matched)` | `0.0, 0.0` |
| 14 | Challenge_21_main | 3 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0, 1.0, 1.0` |
| 15 | Challenge_22_main | 1 | Dodecad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(12) * x + sp.Integ` |
| 16 | Challenge_23_main | 3 | Dodecad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(2) * x + sp.Intege, (sp.Integer(2) * x + sp.Intege, (sp.Integer(2) *` |
| 17 | Challenge_24_main | 3 | Octad | 201722446715273762035442184459211859104840804451418333787815/327492496708919450677722245194987881864571467765964782332506 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(4) * y + sp.Intege, (sp.Integer(4) * y + sp.Intege, (sp.Integer(4) *` |
| 18 | Challenge_25_main | 1 | Hexadecad | 403444893430547524070884368918423718209681608902836667575630/529214943424193212713164429654199740969412272217383116120321 | `PhysicsALU.photon_energy` | `sp.sympify('397564209/20000000` |
| 19 | Challenge_26_main | 1 | Hexadecad | 201722446715273762035442184459211859104840804451418333787815/327492496708919450677722245194987881864571467765964782332506 | `PhysicsALU.compton_wavelength` | `float(sp.Rational('18931629/85` |
| 20 | Challenge_27_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0` |
| 21 | Challenge_28_main | 3 | Octad | 0/1 | `typed_default (no ALU route matched)` | `0.0, 0.0, 0.0` |
| 22 | Challenge_29_main | 2 | Dodecad | 403444893430547524070884368918423718209681608902836667575630/529214943424193212713164429654199740969412272217383116120321 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(1) * lambda_ + sp., (sp.Integer(1) * lambda_ + sp.` |
| 23 | Challenge_3_main | 1 | Dodecad | 403444893430547524070884368918423718209681608902836667575630/529214943424193212713164429654199740969412272217383116120321 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(3) * m + sp.Intege` |
| 24 | Challenge_30_main | 1 | Dodecad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(1) * phi + sp.Inte` |
| 25 | Challenge_31_main | 2 | Hexadecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0, 1.0` |
| 26 | Challenge_32_main | 3 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0, 1.0, 1.0` |
| 27 | Challenge_33_main | 3 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `{1}, 1.0, 1.0` |
| 28 | Challenge_34_main | 1 | Octad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(5) * a + sp.Intege` |
| 29 | Challenge_35_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `[float(12)]` |
| 30 | Challenge_36_main | 2 | Dodecad | 403444893430547524070884368918423718209681608902836667575630/529214943424193212713164429654199740969412272217383116120321 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(4) * k + sp.Intege, (sp.Integer(4) * k + sp.Intege` |
| 31 | Challenge_37_main | 1 | Hexadecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `(1,)` |
| 32 | Challenge_38_main | 1 | Dodecad | 403444893430547524070884368918423718209681608902836667575630/529214943424193212713164429654199740969412272217383116120321 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(8) * T + sp.Intege` |
| 33 | Challenge_39_main | 1 | Hexadecad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(3) * n + sp.Intege` |
| 34 | Challenge_4_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `(800,)` |
| 35 | Challenge_40_main | 1 | Octad | 201722446715273762035442184459211859104840804451418333787815/327492496708919450677722245194987881864571467765964782332506 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(4) * chi + sp.Inte` |
| 36 | Challenge_41_main | 1 | Octad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `2.0` |
| 37 | Challenge_42_main | 6 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `3.0, 3.0, True, True, True, True` |
| 38 | Challenge_43_main | 4 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `4.0, 4.0, 4.0, 4.0` |
| 39 | Challenge_44_main | 3 | Hexadecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0, 1.0, 1.0` |
| 40 | Challenge_45_main | 1 | Hexadecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `True` |
| 41 | Challenge_46_main | 2 | Octad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `[float(1)], [float(1)]` |
| 42 | Challenge_47_main | 1 | Octad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0` |
| 43 | Challenge_48_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0` |
| 44 | Challenge_49_main | 1 | Dodecad | 201722446715273762035442184459211859104840804451418333787815/327492496708919450677722245194987881864571467765964782332506 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(8) * z + sp.Intege` |
| 45 | Challenge_5_main | 1 | Octad | 201722446715273762035442184459211859104840804451418333787815/327492496708919450677722245194987881864571467765964782332506 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(16) * alpha + sp.I` |
| 46 | Challenge_50_main | 1 | Hexadecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `123` |
| 47 | Challenge_51_main | 1 | Hexadecad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(5) * x + sp.Intege` |
| 48 | Challenge_52_main | 1 | Hexadecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `2.0` |
| 49 | Challenge_53_main | 2 | Dodecad | 403444893430547524070884368918423718209681608902836667575630/529214943424193212713164429654199740969412272217383116120321 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(8) * d + sp.Intege, (sp.Integer(8) * d + sp.Intege` |
| 50 | Challenge_54_main | 2 | Hexadecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `(174,), (174,)` |
| 51 | Challenge_55_main | 2 | Hexadecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0, 1.0` |
| 52 | Challenge_56_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `[float(1)]` |
| 53 | Challenge_57_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `[float(3)]` |
| 54 | Challenge_58_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `{182}` |
| 55 | Challenge_59_main | 3 | Dodecad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(3) * M + sp.Intege, (sp.Integer(3) * M + sp.Intege, (sp.Integer(3) *` |
| 56 | Challenge_6_main | 2 | Hexadecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `(2,), 2.0` |
| 57 | Challenge_60_main | 1 | Hexadecad | 201722446715273762035442184459211859104840804451418333787815/327492496708919450677722245194987881864571467765964782332506 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(8) * Delta_k_sq + ` |
| 58 | Challenge_61_main | 2 | Hexadecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `2, 2.0` |
| 59 | Challenge_62_main | 3 | Dodecad | 403444893430547524070884368918423718209681608902836667575630/529214943424193212713164429654199740969412272217383116120321 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(2) * phi + sp.Inte, (sp.Integer(2) * phi + sp.Inte, (sp.Integer(2) *` |
| 60 | Challenge_63_main | 2 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0, 1.0` |
| 61 | Challenge_64_main | 1 | Octad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `5.0` |
| 62 | Challenge_65_main | 1 | Dodecad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(7) * psi + sp.Inte` |
| 63 | Challenge_66_main | 1 | Dodecad | 201722446715273762035442184459211859104840804451418333787815/327492496708919450677722245194987881864571467765964782332506 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(16) * q + sp.Integ` |
| 64 | Challenge_67_main | 1 | Dodecad | 268963262287031682713922912612282478806454405935224445050420/394733312280677371356202973348058501566185069249770893595111 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(12) * d + sp.Integ` |
| 65 | Challenge_68_main | 1 | Hexadecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0` |
| 66 | Challenge_69_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `1.0` |
| 67 | Challenge_7_main | 1 | Octad | 403444893430547524070884368918423718209681608902836667575630/529214943424193212713164429654199740969412272217383116120321 | `Symbolic-construction (Triple Delta ` | `(sp.Integer(1) * F + sp.Intege` |
| 68 | Challenge_70_main | 1 | Octad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `4.0` |
| 69 | Challenge_8_main | 3 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `3.0, 3.0, 3.0` |
| 70 | Challenge_9_main | 1 | Dodecad | 1/1 | `Lattice-Snap numeric (phase-locked)` | `3.0` |
