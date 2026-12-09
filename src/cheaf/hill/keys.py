#!/usr/bin/env python3

import math
import random
from cheaf import io


def _det_mod(matrix: list[list[int]], mod: int = 26) -> int:
    n = len(matrix)
    if n == 1:
        return matrix[0][0] % mod
    if n == 2:
        return (matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]) % mod
    det = 0
    for c in range(n):
        sub = [row[:c] + row[c + 1:] for row in matrix[1:]]
        sign = -1 if (c % 2 == 1) else 1
        det = (det + sign * matrix[0][c] * _det_mod(sub, mod)) % mod
    return det


def _mod_inv(a: int, mod: int = 26) -> int:
    a %= mod
    for x in range(1, mod):
        if (a * x) % mod == 1:
            return x
    raise ValueError(f"Pas d'inverse modulaire pour {a} mod {mod}")


def invertMatrixMod(matrix: list[list[int]], mod: int = 26) -> list[list[int]]:
    n = len(matrix)
    det = _det_mod(matrix, mod)
    if math.gcd(det, mod) != 1:
        raise ValueError("La matrice de clé Hill n'est pas inversible modulo 26.")
    det_inv = _mod_inv(det, mod)

    if n == 1:
        return [[det_inv % mod]]

    cofactors = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            sub = [
                [matrix[i][j] for j in range(n) if j != c]
                for i in range(n) if i != r
            ]
            sign = -1 if ((r + c) % 2 == 1) else 1
            cofactors[r][c] = (sign * _det_mod(sub, mod)) % mod

    adj = [[cofactors[c][r] for c in range(n)] for r in range(n)]
    return [[(adj[r][c] * det_inv) % mod for c in range(n)] for r in range(n)]


def parseKey(key: str) -> list[list[int]]:
    table = io.table.getTable()
    key = key.strip()
    if ',' in key or ' ' in key:
        tokens = [t for t in key.replace(',', ' ').split() if t]
        nums = [int(t) % 26 for t in tokens]
    else:
        nums = [table[c.lower()] for c in key if c.lower() in table]

    n = math.isqrt(len(nums))
    if n == 0 or n * n != len(nums):
        raise ValueError(
            "La clé Hill doit contenir un carré parfait d'éléments (ex: 4 lettres/nombres pour 2x2, 9 pour 3x3)."
        )
    matrix = [nums[i * n:(i + 1) * n] for i in range(n)]
    if math.gcd(_det_mod(matrix, 26), 26) != 1:
        raise ValueError("La matrice de clé Hill générée/fournie n'est pas inversible mod 26.")
    return matrix


def genKey(length: int = 2) -> str:
    # Accept either matrix dimension n (e.g. 2 -> 2x2) or total square length (e.g. 4 -> 2x2, 9 -> 3x3)
    if length <= 0:
        length = 2
    if length >= 4 and math.isqrt(length) ** 2 == length:
        n = math.isqrt(length)
    else:
        n = length

    alphabet = io.table.getAlphabetTable()
    while True:
        nums = [random.randint(0, 25) for _ in range(n * n)]
        matrix = [nums[i * n:(i + 1) * n] for i in range(n)]
        if math.gcd(_det_mod(matrix, 26), 26) == 1:
            return "".join(alphabet[x] for x in nums)
