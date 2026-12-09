#!/usr/bin/env python 3

import random

from cheaf import io



def genKey() -> str:
    alphabet: list[str] = io.table.getAlphabetTable()

    return random.choice(alphabet)

