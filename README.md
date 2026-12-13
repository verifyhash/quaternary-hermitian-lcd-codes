# New Best-Known Quaternary Hermitian LCD Codes ($n \le 30$) and Maximal-Entanglement Binary EAQECCs

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25140381.svg)](https://doi.org/10.5281/zenodo.25140381)

## Summary

This release provides **9 explicit quaternary Hermitian linear complementary dual (LCD) codes** $[n, k, d]_4^H$ over $\mathbb{F}_4 = \mathbb{F}_2[\omega]/(\omega^2 + \omega + 1)$ of length $n \le 30$ that strictly improve the best-known lower bounds on $d_4^H(n, k)$ in the canonical table of Araya and Harada (2024, Table 6) as well as the 2026 updates of Abdukhalikov, Ho, and Shat (2026) and Lee (2026):

- **4 previously open parameters closed to exact optimality** (attaining the known linear code upper bound $d_{\text{linear}}(n, k)$ from Grassl's `codetables.de` and Araya & Harada 2024, Table 6):
  - **`[21, 8, 10]_4^H`** ($d_4^H(21, 8) = 10$, previously `9-10`)
  - **`[25, 5, 16]_4^H`** ($d_4^H(25, 5) = 16$, previously `15-16`)
  - **`[28, 7, 16]_4^H`** ($d_4^H(28, 7) = 16$, previously `15-16`)
  - **`[29, 5, 19]_4^H`** ($d_4^H(29, 5) = 19$, previously `18-19`)
- **5 additional open lower bounds strictly improved by $+1$**:
  - **`[24, 8, 12]_4^H`** (`12-13`, previously `11-13`; attains $d_{\text{BKLC}}(24, 8) = 12$)
  - **`[26, 9, 12]_4^H`** (`12-13`, previously `11-13`; attains $d_{\text{BKLC}}(26, 9) = 12$)
  - **`[27, 10, 12]_4^H`** (`12-13`, previously `11-13`; attains $d_{\text{BKLC}}(27, 10) = 12$)
  - **`[29, 7, 16]_4^H`** (`16-17`, previously `15-17`; attains $d_{\text{BKLC}}(29, 7) = 16$, with zero zero-columns and $A_{16} = 246$)
  - **`[29, 8, 15]_4^H`** (`15-16`, previously `14-16`)
- **Maximal-Entanglement Quantum Coding Corollary:** Every $[n, k, d]_4^H$ Hermitian LCD code has Hermitian hull dimension $\dim(C \cap C^{\perp_H}) = 0$ and yields a maximal-entanglement binary entanglement-assisted quantum error-correcting code (EAQECC) $[[n, k, d; n-k]]_2$ (Guenda, Jitman, & Gulliver, 2018). All 9 induced binary EAQECCs strictly improve entries in Table IV of Li, Ezerman, Li, Ling, and Sun (2026), including four exact same-$(n, k, c)$ distance improvements (`+2` on `[[28, 7, 16; 21]]_2` and `[[29, 5, 19; 24]]_2`; `+1` on `[[26, 9, 12; 17]]_2` and `[[27, 10, 12; 17]]_2`).

> **Why Quaternary Hermitian LCD Codes Matter:** Carlet, Mesnager, Tang, Qi, and Pellikaan (2018) proved that every linear code over $\mathbb{F}_q$ ($q \ge 4$) is monomially equivalent to a Euclidean LCD code and every linear code over $\mathbb{F}_{q^2}$ ($q \ge 3$) is equivalent to a Hermitian LCD code. Consequently, binary Euclidean ($q=2$), ternary Euclidean ($q=3$), and **quaternary Hermitian ($q^2=4$)** LCD codes are the exact three finite-field regimes where the LCD constraint is algebraically nontrivial and can strictly restrict the maximum achievable minimum distance.

---

## Main Results: Comparison Against Published Bounds

All metrics below are generated directly from [`codes/index.json`](codes/index.json) and independently verified by exhaustive enumeration of all $4^k$ codewords in [`verify_quaternary_hermitian_lcd.py`](verify_quaternary_hermitian_lcd.py).

| Explicit Code $[n, k, d]_4^H$ | Prior Bound (AH24 Table 6 / 2026) | Updated $d_4^H(n, k)$ | Linear `codetables.de` (Matches BKLC?) | $A_d$ (Projective) | $\operatorname{rank}(G G^\dagger)$ | Generator Matrix |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `[21, 8, 10]_4^H` | `9-10` | **10 (Optimal; attains linear UB)** | `10` (Yes) | `504` (`168`) | `8/8` (`det=1`) | [`hlcd_21_8_10.txt`](codes/hlcd_21_8_10.txt) |
| `[24, 8, 12]_4^H` | `11-13` | **12-13** (+1) | `12-13` (Yes) | `570` (`190`) | `8/8` (`det=1`) | [`hlcd_24_8_12.txt`](codes/hlcd_24_8_12.txt) |
| `[25, 5, 16]_4^H` | `15-16` | **16 (Optimal; attains linear UB)** | `16` (Yes) | `210` (`70`) | `5/5` (`det=1`) | [`hlcd_25_5_16.txt`](codes/hlcd_25_5_16.txt) |
| `[26, 9, 12]_4^H` | `11-13` | **12-13** (+1) | `12-13` (Yes) | `381` (`127`) | `9/9` (`det=1`) | [`hlcd_26_9_12.txt`](codes/hlcd_26_9_12.txt) |
| `[27, 10, 12]_4^H` | `11-13` | **12-13** (+1) | `12-13` (Yes) | `792` (`264`) | `10/10` (`det=1`) | [`hlcd_27_10_12.txt`](codes/hlcd_27_10_12.txt) |
| `[28, 7, 16]_4^H` | `15-16` | **16 (Optimal; attains linear UB)** | `16` (Yes) | `546` (`182`) | `7/7` (`det=1`) | [`hlcd_28_7_16.txt`](codes/hlcd_28_7_16.txt) |
| `[29, 5, 19]_4^H` | `18-19` | **19 (Optimal; attains linear UB)** | `19` (Yes) | `153` (`51`) | `5/5` (`det=1`) | [`hlcd_29_5_19.txt`](codes/hlcd_29_5_19.txt) |
| `[29, 7, 16]_4^H` | `15-17` | **16-17** (+1) | `16-17` (Yes) | `246` (`82`) | `7/7` (`det=1`) | [`hlcd_29_7_16.txt`](codes/hlcd_29_7_16.txt) |
| `[29, 8, 15]_4^H` | `14-16` | **15-16** (+1) | `16` (No) | `303` (`101`) | `8/8` (`det=1`) | [`hlcd_29_8_15.txt`](codes/hlcd_29_8_15.txt) |

*Notes:*
- Prior bounds reflect Araya & Harada (2024, Table 6) together with the 2026 improvements of Abdukhalikov, Ho, & Shat (arXiv:2609.31300v1, Sep 2026: `[21,7,11]`, `[26,12,10]`, `[26,13,9]`, `[27,7,15]`, `[27,9,13]`, `[30,15,10]`) and Lee (Dec 2026: `[27,6,16]`, `[30,6,18]`, `[30,8,16]`). At `(25, 5)` and `(28, 7)`, Abdukhalikov et al. (2026) reported `[25, 5, 15]_4^H` and `[28, 7, 15]_4^H`, which our `[25, 5, 16]_4^H` and `[28, 7, 16]_4^H` strictly improve to the linear upper bound.
- Every code has **zero zero-columns** (full coordinate support), full generator rank $k$, and Hermitian Gram determinant $\det(G G^\dagger) = 1 \neq 0$ in $\mathbb{F}_4$.
- For `[29, 7, 16]_4^H`, in addition to matching $d_{\text{BKLC}}(29, 7) = 16$ without any zero coordinate, its minimum-weight codeword count $A_{16} = 246$ ($82$ projective) is strictly smaller than that of `[28, 7, 16]_4^H` ($A_{16} = 546$, $182$ projective).

---

## Induced Maximal-Entanglement Binary EAQECCs

By the Hermitian-hull EAQECC construction (Brun, Devetak, & Hsieh, 2006; Guenda, Jitman, & Gulliver, 2018), any quaternary Hermitian LCD code $[n, k, d]_4^H$ satisfies $\dim(C \cap C^{\perp_H}) = 0$ and yields a binary EAQECC $[[n, k, d; c]]_2$ with $c = n - k$. Under the standard EAQECC partial order ($n' \le n$, $k' \ge k$, $d' \ge d$, $c' \le c$ with at least one strict inequality), all 9 induced codes strictly dominate entries in Table IV of Li, Ezerman, Li, Ling, and Sun (2026, arXiv:2607.02170):

| Quaternary Hermitian LCD Code | Induced Binary EAQECC | Comparison Code in Li et al. (2026, Table IV) | Strict Parameter Gain |
| :--- | :---: | :---: | :---: |
| `[21, 8, 10]_4^H` | `[[21, 8, 10; 13]]_2` | `[[22, 8, 9; 14]]_2` | `n-1, d+1, c-1` |
| `[24, 8, 12]_4^H` | `[[24, 8, 12; 16]]_2` | `[[25, 8, 11; 17]]_2` | `n-1, d+1, c-1` |
| `[25, 5, 16]_4^H` | `[[25, 5, 16; 20]]_2` | `[[26, 5, 15; 21]]_2` | `n-1, d+1, c-1` |
| `[26, 9, 12]_4^H` | `[[26, 9, 12; 17]]_2` | `[[26, 9, 11; 17]]_2` | `d+1` |
| `[27, 10, 12]_4^H` | `[[27, 10, 12; 17]]_2` | `[[27, 10, 11; 17]]_2` | `d+1` |
| `[28, 7, 16]_4^H` | `[[28, 7, 16; 21]]_2` | `[[28, 7, 14; 21]]_2` | `d+2` |
| `[29, 5, 19]_4^H` | `[[29, 5, 19; 24]]_2` | `[[29, 5, 17; 24]]_2` | `d+2` |
| `[29, 7, 16]_4^H` | `[[29, 7, 16; 22]]_2` | `[[29, 6, 16; 23]]_2` | `k+1, c-1` |
| `[29, 8, 15]_4^H` | `[[29, 8, 15; 21]]_2` | `[[30, 8, 14; 22]]_2` | `n-1, d+1, c-1` |

---

## Field & Matrix Conventions

- Finite field: $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ with $\omega^2 = \omega + 1$ and characteristic $2$.
- Symbol encoding in [`codes/*.txt`](codes/) and [`codes/index.json`](codes/index.json): `0` $= 0$, `1` $= 1$, `2` $= \omega$, `3` $= \omega^2$.
- Hermitian conjugation: $\bar{x} = x^2$, mapping `0 -> 0`, `1 -> 1`, `2 -> 3`, `3 -> 2`.
- Hermitian Gram matrix: $M = G G^\dagger \in \mathbb{F}_4^{k \times k}$ with entries $M_{ij} = \sum_{t=1}^n G_{it} \overline{G_{jt}}$. A full-rank $k \times n$ generator matrix $G$ generates a Hermitian LCD code if and only if $\operatorname{rank}_{\mathbb{F}_4}(G G^\dagger) = k$ (equivalently, $\det(G G^\dagger) \neq 0$).

---

## Independent Verification

### Zero-Dependency Python 3 Verifier

```bash
python3 verify_quaternary_hermitian_lcd.py
```

The verifier requires only the Python 3 standard library and exhaustively checks:
1. Byte-for-byte agreement between [`codes/index.json`](codes/index.json) and every individual [`codes/hlcd_*.txt`](codes/) generator matrix file.
2. Full generator rank $\operatorname{rank}_{\mathbb{F}_4}(G) = k$ and zero zero-columns.
3. Exact Hermitian symmetry, rank $k$, and nonzero determinant of $G G^\dagger$.
4. Exhaustive enumeration over all $4^k$ codewords (up to $4^{10} = 1{,}048{,}576$ codewords), checking exact minimum distance $d$, exact multiplicity $A_d$, exact complete weight enumerator $W_C(x)$, $\sum A_w = 4^k$, and $3 \mid A_w$ ($w > 0$).
5. Negative mutation controls confirming that perturbing a matrix entry fails weight-enumerator verification and that a Hermitian self-orthogonal matrix fails the LCD rank/determinant check.

### Magma Verification

An independent Magma script is also included at [`codes/verify_magma.m`](codes/verify_magma.m):

```bash
magma codes/verify_magma.m
```

### Integrity Check

```bash
sha256sum -c SHA256SUMS
```

---

## References

1. **M. Araya and M. Harada**, *"On the minimum weights of quaternary Hermitian LCD codes"*, *Cryptography and Communications*, Vol. 16, No. 6, pp. 1539–1558, 2024. DOI: `10.1007/s12095-024-00733-y`. (Table 6: bounds on $d_4^H(n, k)$ for $n \le 30$.)
2. **K. Abdukhalikov, D. Ho, and R. M. Shat**, *"New distance bounds for one-generator quasi-cyclic codes with applications to Hermitian LCD codes and entanglement-assisted quantum codes"*, arXiv:2609.31300v1, September 2026.
3. **Y.-J. Lee**, *"Quaternary Hermitian LCD Extensions Attaining the Minimum Distance of a Selected Subcode"*, GitHub repository `lee-young-jik/Quaternary-Hermitian-LCD-Extensions-Attaining-the-Minimum-Distance-of-a-Selected-Subcode`, December 2026.
4. **Y. Li, M. F. Ezerman, S. Li, S. Ling, and Z. Sun**, *"Generalized extended codes with applications in entanglement-assisted qubit and qutrit codes"*, arXiv:2607.02170, July 2026. (Table IV.)
5. **K. Ishizuka**, *"Construction of quaternary Hermitian LCD codes"*, *Cryptography and Communications*, Vol. 15, pp. 455–467, 2023 (arXiv:2207.00801).
6. **C. Carlet and S. Guilley**, *"Complementary Dual Codes for Counter-Measures to Side-Channel Attacks"*, *Advances in Mathematics of Communications*, Vol. 10, No. 1, pp. 131–150, 2016.
7. **C. Carlet, S. Mesnager, C. Tang, Y. Qi, and R. Pellikaan**, *"Linear codes over $\mathbb{F}_q$ are equivalent to LCD codes for $q > 3$"*, *IEEE Transactions on Information Theory*, Vol. 64, No. 4, pp. 3010–3017, 2018.
8. **K. Guenda, S. Jitman, and T. A. Gulliver**, *"Constructions of good entanglement-assisted quantum error correcting codes"*, *Designs, Codes and Cryptography*, Vol. 86, pp. 121–136, 2018.
9. **L. Lu, X. Zhan, S. Yang, and H. Cao**, *"Optimal Quaternary Hermitian LCD codes"*, arXiv:2010.10166, 2020.
10. **M. Grassl**, *Bounds on the minimum distance of linear codes and quantum codes*, online database at `https://www.codetables.de/` (accessed December 2026).

---

## License

MIT License. See [`LICENSE`](LICENSE).
