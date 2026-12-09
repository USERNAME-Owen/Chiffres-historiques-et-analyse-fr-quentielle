#!/usr/bin/env python3

from . import io  # Override the default io module (no problem for now)
from . import caesar
from . import vigenere
from . import hill


def main():
    parser = io.argshandler.setParser()
    args = parser.parse_args()

    if getattr(args, 'file', False):
        with open(args.text, 'r', encoding='utf-8') as file:
            args.text = file.read()

    match args.command, args.cipher:
        case 'encrypt', 'caesar':
            print(caesar.encrypt.plainSubs(args.text, args.key))
        case 'decrypt', 'caesar':
            print(caesar.decrypt.plainSubs(args.text, args.key))
        case 'keygen', 'caesar':
            print(caesar.keys.genKey())
        case 'crack', 'caesar':
            key, plain = caesar.crack.freqAnalysis(args.text)
            print(f"Clé trouvée : {key}")
            print(plain)

        case 'encrypt', 'vigenere':
            print(vigenere.encrypt.plainSubs(args.text, args.key))
        case 'decrypt', 'vigenere':
            print(vigenere.decrypt.plainSubs(args.text, args.key))
        case 'keygen', 'vigenere':
            print(vigenere.keys.genKey(int(args.length)))
        case 'crack', 'vigenere':
            key, plain = vigenere.crack.freqAnalysis(args.text, args.length)
            print(f"Clé trouvée : {key}")
            print(plain)

        case 'encrypt', 'hill':
            print(hill.encrypt.plainSubs(args.text, args.key))
        case 'decrypt', 'hill':
            print(hill.decrypt.plainSubs(args.text, args.key))
        case 'keygen', 'hill':
            print(hill.keys.genKey(int(args.length)))
        case 'crack', 'hill':
            key, plain = hill.crack.freqAnalysis(args.text, args.length)
            print(f"Clé trouvée : {key}")
            print(plain)


if __name__ == "__main__":
    main()
