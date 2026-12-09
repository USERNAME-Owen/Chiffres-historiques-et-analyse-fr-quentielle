#!/usr/bin/env python3

import os
import json


def getRootPath() -> str:
    dir: str = os.path.realpath(__file__)

    while os.path.basename(dir) != "cheaf":
        dir = os.path.dirname(dir)

    return dir


def getDataPath() -> str:
    return os.path.join(
        getRootPath(),
        "data",
    )


def getAlphabetPath() -> str:
    return os.path.join(
        getDataPath(),
        "alphabet.json",
    )


def getFreqPath() -> str:
    return os.path.join(
        getDataPath(),
        "french_freq.json",
    )


def read(path: str):
    with open(path, encoding="utf-8") as file:
        return json.load(file)


def getAlphabetTable() -> list[str]:
    return read(getAlphabetPath())


def getTable() -> dict[str, int]:
    alphabet = getAlphabetTable()
    return {char: idx for idx, char in enumerate(alphabet)}


def getFreqTable() -> dict[str, float]:
    return read(getFreqPath())
