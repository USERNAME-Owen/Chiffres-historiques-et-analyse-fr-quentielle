#!/usr/bin/env python3

from cheaf import caesar


def plainSubs(cipher: str, key: str) -> str:
    return caesar.encrypt.plainSubs(cipher, key, decrypt=True)
