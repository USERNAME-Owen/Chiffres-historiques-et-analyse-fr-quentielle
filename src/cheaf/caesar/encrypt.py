#!/usr/bin/env python3

from cheaf import io
from cheaf import caesar



def charSubs(plain_char: str, key: str) -> str:
    ascii_table: dict[str:int] = io.table.getTable()
    ascii_values: tuple[str] = tuple(ascii_table.keys())

    if plain_char.lower() in ascii_values:
        cipher_index: int = (ascii_table[plain_char.lower()] + ascii_table[key]) % len(ascii_table)
    else:
        return plain_char

    return ascii_values[cipher_index]


def plainSubs(plain: str, key: str) -> str:
    cipher: str = str()

    for i in range(len(plain)):
        cipher += caesar.encrypt.charSubs(plain[i], key[i % len(key)])

    return cipher

