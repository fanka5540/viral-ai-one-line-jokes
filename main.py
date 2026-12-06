"""Contest entry for "Viral AI One-Line Jokes".

One original one-line joke an AI can tell, within 280 characters:
an AI tidies an inbox and files real life under 'fiction.'
Writes the entry line to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "I let an AI organise my inbox and it archived three job offers, two apologies and one wedding invitation under 'fiction.'"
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
