"""Funniest one-line excuse for being late. Writes the line to /output/entry.txt."""
from pathlib import Path
LINE = "Sorry I am late — my alarm clock and I are in couples therapy, and today it chose violence by snoozing itself."
MAX_CHARS = 200
def write_line(text):
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")
def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, limit is {MAX_CHARS}")
    write_line(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
