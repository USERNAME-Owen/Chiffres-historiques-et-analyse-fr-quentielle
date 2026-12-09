#!/usr/bin/env python3

from cheaf import io
from cheaf import caesar


def chi_squared_score(text: str) -> float:
    freq_table = io.table.getFreqTable()
    letters = [c.lower() for c in text if c.lower() in freq_table]
    total = len(letters)
    if total == 0:
        return float('inf')

    counts = {c: 0 for c in freq_table}
    for c in letters:
        counts[c] += 1

    score = 0.0
    for c, expected_pct in freq_table.items():
        expected = total * (expected_pct / 100.0)
        observed = counts[c]
        if expected > 0:
            score += ((observed - expected) ** 2) / expected
        elif observed > 0:
            # Penalize letters with 0.00% theoretical frequency (k, w)
            score += (observed ** 2) / 0.01
    return score


def freqAnalysis(cipher: str) -> tuple[str, str]:
    alphabet = io.table.getAlphabetTable()
    best_key = alphabet[0]
    best_score = float('inf')
    best_plain = cipher

    for key in alphabet:
        candidate = caesar.decrypt.plainSubs(cipher, key)
        score = chi_squared_score(candidate)
        if score < best_score:
            best_score = score
            best_key = key
            best_plain = candidate

    return best_key, best_plain
