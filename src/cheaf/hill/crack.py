#!/usr/bin/env python3

import math
from cheaf import io
from cheaf import caesar
from cheaf.hill import keys as hill_keys
from cheaf.hill import decrypt as hill_decrypt


def freqAnalysis(cipher: str, dim: int | None = None) -> tuple[str, str]:
    n = dim if (dim and dim >= 2) else 2
    if n != 2:
        raise ValueError("L'analyse fréquentielle Hill sans texte clair connu supporte la dimension 2x2 (dim=2).")

    table = io.table.getTable()
    alphabet = io.table.getAlphabetTable()
    letters = [table[c.lower()] for c in cipher if c.lower() in table]
    if len(letters) < 4:
        raise ValueError("Texte chiffré trop court pour l'analyse fréquentielle de Hill.")

    if len(letters) % 2 != 0:
        letters = letters[:-1]

    bigram_counts: dict[tuple[int, int], int] = {}
    for i in range(0, len(letters), 2):
        bg = (letters[i], letters[i + 1])
        bigram_counts[bg] = bigram_counts.get(bg, 0) + 1

    top_cipher_bgs = [bg for bg, _ in sorted(bigram_counts.items(), key=lambda x: -x[1])[:8]]
    common_fr_bgs = [
        (table['e'], table['s']),
        (table['d'], table['e']),
        (table['l'], table['e']),
        (table['e'], table['n']),
        (table['r'], table['e']),
        (table['n'], table['t']),
        (table['o'], table['n']),
        (table['e'], table['r']),
        (table['t'], table['e']),
        (table['a'], table['i']),
        (table['e'], table['t']),
        (table['s'], table['e']),
        (table['q'], table['u']),
        (table['u'], table['e']),
    ]

    common_trigrams = ("les", "des", "ent", "que", "ion", "ait", "est", "par", "pas", "une", "dan", "ans")

    best_score = float('inf')
    best_key = "bcdf"
    best_plain = cipher

    def _score_french(text: str) -> float:
        chi2 = caesar.crack.chi_squared_score(text)
        only_letters = "".join(c.lower() for c in text if c.lower() in table)
        bonus = sum(only_letters.count(tg) for tg in common_trigrams) * 4.0
        return chi2 - bonus

    def _try_matrix(mat: list[list[int]]):
        nonlocal best_score, best_key, best_plain
        if math.gcd(hill_keys._det_mod(mat, 26), 26) != 1:
            return
        key_str = "".join(alphabet[mat[r][c]] for r in range(2) for c in range(2))
        plain = hill_decrypt.plainSubs(cipher, key_str)
        score = _score_french(plain)
        if score < best_score:
            best_score = score
            best_key = key_str
            best_plain = plain

    for i in range(len(common_fr_bgs)):
        for j in range(len(common_fr_bgs)):
            if i == j:
                continue
            p1, p2 = common_fr_bgs[i], common_fr_bgs[j]
            p_mat = [[p1[0], p2[0]], [p1[1], p2[1]]]
            if math.gcd(hill_keys._det_mod(p_mat, 26), 26) != 1:
                continue
            p_inv = hill_keys.invertMatrixMod(p_mat, 26)

            for ci in range(len(top_cipher_bgs)):
                for cj in range(len(top_cipher_bgs)):
                    if ci == cj:
                        continue
                    c1, c2 = top_cipher_bgs[ci], top_cipher_bgs[cj]
                    c_mat = [[c1[0], c2[0]], [c1[1], c2[1]]]
                    k_mat = [
                        [
                            (c_mat[0][0] * p_inv[0][0] + c_mat[0][1] * p_inv[1][0]) % 26,
                            (c_mat[0][0] * p_inv[0][1] + c_mat[0][1] * p_inv[1][1]) % 26,
                        ],
                        [
                            (c_mat[1][0] * p_inv[0][0] + c_mat[1][1] * p_inv[1][0]) % 26,
                            (c_mat[1][0] * p_inv[0][1] + c_mat[1][1] * p_inv[1][1]) % 26,
                        ],
                    ]
                    _try_matrix(k_mat)

    return best_key, best_plain
