#!/usr/bin/env python3

import os
import argparse

from . import io #Override the default io module (no problem for now)
from . import caesar
from . import vigenere



def main():
    parser = io.argshandler.setParser()
    args = parser.parse_args()

    if args.command == 'encrypt' and args.file:
        with open(args.file, 'r') as file:
            args.text = file.read()

    match args.command, args.cipher:
        case 'encrypt', 'caesar':
            print(caesar.encrypt.plainSubs(args.text, args.key))
        case 'keygen', 'caesar':
            print(caesar.keys.genKey())
        case 'encrypt', 'vigenere':
            print(vigenere.encrypt.plainSubs(args.text, args.key))
        case 'keygen', 'vigenere':
            print(vigenere.keys.genKey(int(args.lenght)))
        case _, 'hill':
            pass



if __name__ == "__main__":
    main()

