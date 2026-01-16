# spell.py
import sys
import string

if len(sys.argv) != 2:
    print("Usage: python spell.py filename")
    sys.exit()

filename = sys.argv[1]

# Load dictionary
with open("dictionary.txt", "r") as d:
    dictionary = set(word.strip().lower() for word in d)

with open(filename, "r") as file:
    text = file.read().lower()

# Remove punctuation
for p in string.punctuation:
    text = text.replace(p, "")

words = text.split()

misspelled = set(word for word in words if word not in dictionary)

for word in sorted(misspelled):
    print(word)
