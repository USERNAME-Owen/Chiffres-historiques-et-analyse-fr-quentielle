#!/usr/bin/env python3

from cheaf import caesar



def genKey(lenght: int) -> str:
    key: str = str()
    
    for i in range(lenght):
        key += caesar.keys.genKey()

    return key

