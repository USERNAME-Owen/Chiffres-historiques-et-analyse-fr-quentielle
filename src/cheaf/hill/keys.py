#!/usr/bin/env python3

from cheaf import vigenere



def genKey(length: int) -> str:
    key: str = str()

    for i in range(length):
        key += vigenere.keys.genKey(lenght)

    return key

