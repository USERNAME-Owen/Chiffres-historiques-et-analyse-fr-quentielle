#!/usr/bin/env python3

from cheaf import io
from cheaf import caesar
from cheaf import vigenere


def _index_of_coincidence(letters: list[str]) -> float:
    n = len(letters)
    if n <= 1:
        return 0.0
    counts: dict[str, int] = {}
    for c in letters:
        counts[c] = counts.get(c, 0) + 1
    return sum(v * (v - 1) for v in counts.values()) / (n * (n - 1))


def estimateKeyLength(cipher: str, max_len: int = 16) -> int:
    freq_table = io.table.getFreqTable()
    letters = [c.lower() for c in cipher if c.lower() in freq_table]
    if len(letters) < 4:
        return 1

    expected_ic = sum((p / 100.0) ** 2 for p in freq_table.values())
    max_k = min(max_len, max(1, len(letters) // 3))

    # Score candidate lengths by closeness to French IC, preferring smallest multiple when close
    candidates: list[tuple[float, int]] = []
    for k in range(1, max_k + 1):
        subseqs = [letters[i::k] for i in range(k)]
        avg_ic = sum(_index_of_coincidence(s) for s in subseqs) / k
        candidates.append((abs(avg_ic - expected_ic), k))

    candidates.sort()
    best_diff, best_k = candidates[0]
    # Among candidates within 0.012 of best IC match, pick the smallest key length
    close = [k for diff, k in candidates if diff <= best_diff + 0.012]
    return min(close) if close else best_k


def freqAnalysis(cipher: str, key_length: int | None = None) -> tuple[str, str]:
    freq_table = io.table.getFreqTable()
    letters = [c for c in cipher if c.lower() in freq_table]
    if not letters:
        return "", cipher

    k_len = key_length if (key_length and key_length > 0) else estimateKeyLength(cipher)
    key_chars: list[str] = []

    for i in range(k_len):
        slice_str = "".join(letters[i::k_len])
        sub_key, _ = caesar.crack.freqAnalysis(slice_str)
        key_chars.append(sub_key)

    key = "".join(key_chars)
    plaintext = vigenere.decrypt.plainSubs(cipher, key)
    return key, plaintext
