#!/usr/bin/env python3
"""Standalone zero-dependency exhaustive verifier for 9 explicit quaternary Hermitian LCD codes.

Verifies over F_4 = {0, 1, w, w^2} (w^2 = w + 1, Hermitian conjugation conj(x) = x^2):
  1. Consistency between codes/index.json and individual codes/*.txt matrix files.
  2. Exact dimensions (k x n), valid F_4 symbols, zero zero-columns, full generator rank k.
  3. Exact Hermitian Gram matrix M = G * G^dagger: rank(M) == k and det(M) != 0 (hull dim 0).
  4. Exhaustive enumeration of all 4^k codewords: exact minimum distance d, A_d, and full
     weight enumerator W_C(x) = sum A_w x^w, plus sum(A_w) == 4^k and 3 | A_w for w > 0.
  5. Must-fail negative mutation controls:
     (a) Single-entry perturbation of the final generator matrix entry must fail weight check.
     (b) Hermitian self-orthogonal matrix (rank(G G^dagger) < k) must fail LCD check.
"""

import json
import sys
from collections import Counter
from pathlib import Path

MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
CONJ = [0, 1, 3, 2]
INV = [0, 1, 3, 2]


def parse_matrix_txt(path: Path):
    rows = []
    for line in path.read_text().splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        rows.append(s)
    return rows


def f4_rank(rows):
    k, n = len(rows), len(rows[0])
    A = [r[:] for r in rows]
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, k) if A[i][c]), -1)
        if piv < 0:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = INV[A[r][c]]
        A[r] = [MUL[x][inv] for x in A[r]]
        for i in range(k):
            if i != r and A[i][c]:
                f = A[i][c]
                A[i] = [A[i][j] ^ MUL[f][A[r][j]] for j in range(n)]
        r += 1
    return r


def hermitian_gram_invariants(rows):
    k, n = len(rows), len(rows[0])
    M = [[0] * k for _ in range(k)]
    for i in range(k):
        for j in range(k):
            acc = 0
            for c in range(n):
                acc ^= MUL[rows[i][c]][CONJ[rows[j][c]]]
            M[i][j] = acc
    # Verify M is Hermitian: M[i][j] == conj(M[j][i])
    for i in range(k):
        for j in range(k):
            if M[i][j] != CONJ[M[j][i]]:
                raise AssertionError("Gram matrix is not Hermitian")
    B = [r[:] for r in M]
    det = 1
    rk = 0
    for c in range(k):
        piv = next((i for i in range(rk, k) if B[i][c]), -1)
        if piv < 0:
            det = 0
            continue
        if piv != rk:
            B[rk], B[piv] = B[piv], B[rk]
        det = MUL[det][B[rk][c]]
        inv = INV[B[rk][c]]
        B[rk] = [MUL[x][inv] for x in B[rk]]
        for i in range(rk + 1, k):
            if B[i][c]:
                f = B[i][c]
                B[i] = [B[i][j] ^ MUL[f][B[rk][j]] for j in range(k)]
        rk += 1
    return rk, det


def exhaustive_weight_enumerator(rows):
    k, n = len(rows), len(rows[0])
    lo = [sum(((r[j] & 1) << j) for j in range(n)) for r in rows]
    hi = [sum((((r[j] >> 1) & 1) << j) for j in range(n)) for r in rows]
    cur_lo, cur_hi = [0], [0]
    for i in range(k):
        l1, h1 = lo[i], hi[i]
        l2, h2 = h1, l1 ^ h1
        l3, h3 = l1 ^ h1, l1
        cur_lo = cur_lo + [x ^ l1 for x in cur_lo] + [x ^ l2 for x in cur_lo] + [x ^ l3 for x in cur_lo]
        cur_hi = cur_hi + [x ^ h1 for x in cur_hi] + [x ^ h2 for x in cur_hi] + [x ^ h3 for x in cur_hi]
    wd = Counter((a | b).bit_count() for a, b in zip(cur_lo, cur_hi))
    return {str(w): int(wd[w]) for w in sorted(wd)}


def verify_code_entry(base_dir: Path, entry: dict):
    row_strs = entry["rows"]
    txt_rows = parse_matrix_txt(base_dir / entry["file"])
    if txt_rows != row_strs:
        raise AssertionError(f"{entry['id']}: txt file rows mismatch index.json")

    k = len(row_strs)
    n = len(row_strs[0])
    if n != entry["n"] or k != entry["k"]:
        raise AssertionError(f"{entry['id']}: shape mismatch ({k}x{n})")
    rows = []
    for s in row_strs:
        if len(s) != n or any(ch not in "0123" for ch in s):
            raise AssertionError(f"{entry['id']}: invalid F_4 row")
        rows.append([int(ch) for ch in s])

    zcols = sum(1 for c in range(n) if all(rows[r][c] == 0 for r in range(k)))
    if zcols != entry["zero_columns"] or zcols != 0:
        raise AssertionError(f"{entry['id']}: nonzero zero-column count {zcols}")

    grk = f4_rank(rows)
    if grk != k or grk != entry["generator_rank"]:
        raise AssertionError(f"{entry['id']}: rank(G)={grk} != {k}")

    hrk, det = hermitian_gram_invariants(rows)
    if hrk != k or det == 0 or hrk != entry["hermitian_gram_rank"] or det != entry["hermitian_gram_det"]:
        raise AssertionError(f"{entry['id']}: Hermitian LCD failed (rank={hrk}, det={det})")

    wd = exhaustive_weight_enumerator(rows)
    if sum(wd.values()) != 4 ** k:
        raise AssertionError(f"{entry['id']}: codeword sum mismatch")
    if wd.get("0") != 1:
        raise AssertionError(f"{entry['id']}: A_0 != 1")
    for w_str, cnt in wd.items():
        if int(w_str) > 0 and cnt % 3 != 0:
            raise AssertionError(f"{entry['id']}: A_{w_str}={cnt} not divisible by 3")

    d = min(int(w) for w in wd if int(w) > 0)
    Ad = wd[str(d)]
    if d != entry["d"] or Ad != entry["A_d"] or Ad // 3 != entry["projective_A_d"]:
        raise AssertionError(f"{entry['id']}: distance/multiplicity mismatch (got d={d}, A_d={Ad})")
    if wd != entry["weight_distribution"]:
        raise AssertionError(f"{entry['id']}: full weight enumerator mismatch")

    ea = entry["eaqecc"]
    if (ea["n"], ea["k"], ea["d"], ea["c"]) != (n, k, d, n - k):
        raise AssertionError(f"{entry['id']}: EAQECC parameter mismatch")
    return n, k, d, Ad, hrk, det


def run_negative_mutation_controls(entries):
    # Control 1: Mutate the final coordinate of the final row of the first code -> must fail weight check
    e0 = entries[0]
    mut_rows = [[int(ch) for ch in s] for s in e0["rows"]]
    mut_rows[-1][-1] ^= 1
    mut_wd = exhaustive_weight_enumerator(mut_rows)
    if mut_wd == e0["weight_distribution"]:
        raise AssertionError("Negative control 1 failed: mutated matrix produced identical weight enumerator")

    # Control 2: Hermitian self-orthogonal [4, 2] code [[1, 1, 0, 0], [0, 0, 1, 1]] has G G^dagger = 0 -> must fail LCD
    so_rows = [[1, 1, 0, 0], [0, 0, 1, 1]]
    hrk, det = hermitian_gram_invariants(so_rows)
    if hrk == 2 or det != 0:
        raise AssertionError("Negative control 2 failed: self-orthogonal code erroneously passed LCD check")
    print("[CONTROL] Negative mutation controls PASSED (matrix perturbation rejected; self-orthogonal matrix rejected).")


def main():
    base_dir = Path(__file__).resolve().parent
    idx = json.loads((base_dir / "codes" / "index.json").read_text())
    entries = idx["codes"]
    if len(entries) != idx["count"]:
        raise AssertionError("codes/index.json count mismatch")

    print(f"Verifying {len(entries)} explicit quaternary Hermitian LCD codes over F_4...")
    for entry in entries:
        n, k, d, Ad, hrk, det = verify_code_entry(base_dir, entry)
        status = "CLOSED (attains linear UB)" if entry["closes_open_gap"] else f"NEW LB ({entry['new_interval']})"
        print(
            f"  [PASS] [{n:2d}, {k:2d}, {d:2d}]_4^H | A_d={Ad:4d} ({Ad // 3:3d} proj) "
            f"| rank(G G^H)={hrk}/{k} det={det} | EAQECC [[{n},{k},{d};{n-k}]]_2 | {status}"
        )

    run_negative_mutation_controls(entries)
    print(f"ALL {len(entries)} QUATERNARY HERMITIAN LCD CODES EXHAUSTIVELY VERIFIED (0 errors).")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"VERIFICATION FAILED: {exc}", file=sys.stderr)
        sys.exit(1)
