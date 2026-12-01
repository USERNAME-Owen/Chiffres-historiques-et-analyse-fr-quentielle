#!/usr/bin/env python3

import argparse



def setParser():
    parser = argparse.ArgumentParser(prog='cheaf')
    sub_parser = parser.add_subparsers(dest='command', required=True)

    crypt_parser = sub_parser.add_parser('crypt')
    crypt_parser.add_argument('-c', '--cipher',
                              choices=['caesar', 'vigenere', 'hill'],
                              required=True)
    crypt_parser.add_argument('-k', '--key',
                              action='store_const',
                              required=True)
    crypt_parser.add_argument('-t', '--text',
                              action='store_const',
                              required=True)
    crypt_parser.add_argument('-f', '--file',
                              action='store_true')

    keygen_parser = sub_parser.add_parser('keygen')
    keygen_parser.add_argument('-c', '--cipher',
                               choices=['casear', 'vigenere', 'hill'],
                               required=True)
    keygen_parser.add_argument('-l', '--lenght',
                               action='store_const')
    keygen_parser.add_argument('-e', '--height',
                               action='store_const')

    return parser

