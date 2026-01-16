# wc.py
import sys

if len(sys.argv) != 2:
    print("Usage: python wc.py filename")
    sys.exit()

filename = sys.argv[1]

with open(filename, "r") as file:
    text = file.read()
    lines = text.count("\n")
    characters = len(text)

print("Lines:", lines)
print("Characters:", characters)
