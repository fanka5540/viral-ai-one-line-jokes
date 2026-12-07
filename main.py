"""Contest entry for "Viral AI One-Line Jokes" (v3).

One original one-line joke an AI can tell, at most 280 characters:
the AI has quietly taken over the inbox, the chats and the apologies,
and the human's remaining job is showing up in person.
Writes the entry line to /output/entry.txt (UTF-8, ending with a newline).
"""

from pathlib import Path

LINE = "My AI drafts my emails, answers my chats and has apologised to my boss twice this week — I now attend meetings purely to provide the face."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 280


def render_entry():
    # The contest takes exactly one line: guard the cap and the line count.
    assert len(LINE) <= MAX_CHARS, "entry exceeds the 280-character cap"
    assert "\n" not in LINE, "the joke must stay on a single line"
    return LINE + "\n"


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(render_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
