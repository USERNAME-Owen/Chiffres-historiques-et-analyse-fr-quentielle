#!/usr/bin/env python3

import argparse



def setParser():
    parser = argparse.ArgumentParser(prog='cheaf')
    sub_parser = parser.add_subparsers(dest='command', required=True)

    encrypt_parser = sub_parser.add_parser('encrypt')
    encrypt_parser.add_argument('-c', '--cipher',
                              choices=['caesar', 'vigenere', 'hill'],
                              required=True)
    encrypt_parser.add_argument('-k', '--key',
                              action='store',
                              required=True)
    encrypt_parser.add_argument('-t', '--plain-text',
                              action='store',
                              required=True)
    encrypt_parser.add_argument('-f', '--file',
                              action='store_true')

    decrypt_parser = sub_parser.add_parser('decrypt')
    decrypt_parser.add_argument('-c', '--cipher',
                                choices=['caesar', 'vigenere', 'hill'],
                                required=True)
    decrypt_parser.add_argument('-k', '--key',
                                action="store",
                                required=True)
    decrypt_parser.add_argument('-t', '--plain-text',
                                action='store',
                                required=True)
    decrypt_parser.add_argument('-f', '--file',
                              action='store_true')

    keygen_parser = sub_parser.add_parser('keygen')
    keygen_parser.add_argument('-c', '--cipher',
                               choices=['caesar', 'vigenere', 'hill'],
                               required=True)
    keygen_parser.add_argument('-l', '--lenght',
                               action='store')

    return parser

