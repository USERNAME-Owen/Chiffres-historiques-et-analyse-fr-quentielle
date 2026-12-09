#!/usr/bin/env python3

from cheaf import io


def _parse_key_shift(key: str, table: dict[str, int]) -> int:
    key = key.strip()
    if key.lstrip('-').isdigit():
        return int(key) % len(table)
    k = key.lower()
    if k in table:
        return table[k]
    raise ValueError(f"Clé César invalide: {key!r}")


def charSubs(plain_char: str, key: str, decrypt: bool = False) -> str:
    table: dict[str, int] = io.table.getTable()
    values: tuple[str, ...] = tuple(table.keys())
    lower = plain_char.lower()

    if lower in table:
        shift = _parse_key_shift(key, table)
        if decrypt:
            shift = -shift
        cipher_index: int = (table[lower] + shift) % len(table)
        res = values[cipher_index]
        return res.upper() if plain_char.isupper() else res
    return plain_char


def plainSubs(plain: str, key: str, decrypt: bool = False) -> str:
    if not key:
        raise ValueError("La clé ne peut pas être vide.")
    table = io.table.getTable()
    is_numeric = key.strip().lstrip('-').isdigit()
    cipher: list[str] = []
    key_idx = 0
    for ch in plain:
        if ch.lower() in table:
            sub_key = key if is_numeric else key[key_idx % len(key)]
            cipher.append(charSubs(ch, sub_key, decrypt=decrypt))
            key_idx += 1
        else:
            cipher.append(ch)
    return "".join(cipher)
