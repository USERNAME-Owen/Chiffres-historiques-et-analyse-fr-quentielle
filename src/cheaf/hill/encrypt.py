#!/usr/bin/env python3

from cheaf import io
from cheaf.hill import keys as hill_keys


def _process_hill(text: str, matrix: list[list[int]], pad_char: str = 'x') -> str:
    table = io.table.getTable()
    alphabet = io.table.getAlphabetTable()
    n = len(matrix)

    letter_positions = []
    letters = []
    for idx, ch in enumerate(text):
        if ch.lower() in table:
            letter_positions.append((idx, ch.isupper()))
            letters.append(table[ch.lower()])

    if not letters:
        return text

    padded_count = 0
    while len(letters) % n != 0:
        letters.append(table[pad_char])
        padded_count += 1

    out_nums = []
    for i in range(0, len(letters), n):
        block = letters[i:i + n]
        for r in range(n):
            val = sum(matrix[r][c] * block[c] for c in range(n)) % 26
            out_nums.append(val)

    res = list(text)
    for idx_in_letters, (orig_idx, is_up) in enumerate(letter_positions):
        ch = alphabet[out_nums[idx_in_letters]]
        res[orig_idx] = ch.upper() if is_up else ch

    for extra in range(padded_count):
        res.append(alphabet[out_nums[len(letter_positions) + extra]])

    return "".join(res)


def plainSubs(plain: str, key: str) -> str:
    matrix = hill_keys.parseKey(key)
    return _process_hill(plain, matrix)
