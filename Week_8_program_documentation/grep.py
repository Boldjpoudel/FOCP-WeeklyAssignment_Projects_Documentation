#grep.py
import sys

word, filename = sys.argv[1], sys.argv[2]

for line in open(filename):
    if word in line:
        print(line.rstrip())