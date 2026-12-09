#!/usr/bin/env python3

from cheaf.hill import keys as hill_keys
from cheaf.hill import encrypt as hill_encrypt


def plainSubs(cipher: str, key: str) -> str:
    matrix = hill_keys.parseKey(key)
    inv_matrix = hill_keys.invertMatrixMod(matrix, 26)
    return hill_encrypt._process_hill(cipher, inv_matrix)
