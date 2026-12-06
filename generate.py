"""Contest entry for "Viral AI One-Line Jokes".

One original one-line joke an AI can tell, within 280 characters:
smart-fridge wisdom, late-night hunger, and zero snacks required.
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "I asked my smart fridge for life advice and it said I keep opening it looking for answers that aren't snacks."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
