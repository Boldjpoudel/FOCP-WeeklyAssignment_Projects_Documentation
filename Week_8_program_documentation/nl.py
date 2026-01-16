# nl.py
import sys

# If filename is not given in command line, ask for it
if len(sys.argv) < 2:
    filename = input("Enter the file name: ")
else:
    filename = sys.argv[1]

try:
    with open(filename, "r") as file:
        for number, line in enumerate(file, start=1):
            print(f"{number}\t{line.rstrip()}")
except FileNotFoundError:
    print("Error: File not found.")
