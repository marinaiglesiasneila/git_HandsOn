#!/usr/bin/env python

import sys, re
from argparse import ArgumentParser

parser = ArgumentParser(description = 'Classify a sequence as DNA or RNA')
parser.add_argument("-s", "--seq", type = str, required = True, help = "Input sequence")
parser.add_argument("-m", "--motif", type = str, required = False, help = "Motif")

if len(sys.argv) == 1:
    parser.print_help()
    sys.exit(1)

args = parser.parse_args()

# Convert sequence to uppercase to handle lowercase input
args.seq = args.seq.upper()

# Check that the sequence only contains valid nucleotide characters
if re.search('^[ACGTU]+$', args.seq):
    # If it contains T and U at the same time, it's neither DNA nor RNA
    if re.search('T', args.seq) and re.search('U', args.seq):
        print('The sequence is not DNA nor RNA')
    # If it contains T (but no U), it's DNA
    elif re.search('T', args.seq):
        print('The sequence is DNA')
    # If it contains U (but no T), it's RNA
    elif re.search('U', args.seq):
        print('The sequence is RNA')
    # If it contains neither T nor U, it could be either
    else:
        print('The sequence can be DNA or RNA')
else:
    print('The sequence is not DNA nor RNA')

# Optional motif search
if args.motif:
    args.motif = args.motif.upper()
    print(f'Motif search enabled: looking for motif "{args.motif}" in sequence "{args.seq}"... ', end='')
    if re.search(args.motif, args.seq):
        print("FOUND")
    else:
        print("NOT FOUND")

