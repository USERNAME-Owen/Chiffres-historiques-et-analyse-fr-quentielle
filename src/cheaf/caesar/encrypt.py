#!/usr/bin/env python3

from cheaf import io
from cheaf import caesar



def charSubs(plain_char: str, key: str) -> str:
    ascii_table: dict[str:int] = io.table.getTable()
    ascii_values: tuple[str] = tuple(ascii_table.keys())

    cipher_index: int = (ascii_table[plain_char] - 32 + ascii_table[key] - 32) % len(ascii_table)

    return ascii_values[cipher_index]


def plainSubs(plain: str, key: str, encryption: str) -> str:
    elif len(key) != 1 and encryption == 'caesar':
        raise ValueError(f"'{key}' need to have a lenght of 1")

    cipher: str = str()

    for i in range(len(plain)):
        cipher += caesar.encrypt.charSubs(plain[i], key[i % len(key)])

    return cipher

