"""One-line roast entry: write a single-sentence roast to /output/entry.txt.

The program is deterministic: it always writes the same fixed line, encoded
as UTF-8, with no trailing newline, and it never touches anything else in
/output. Standard library only, no network, no input.
"""

import os

LINE = "It wooed the rubric so hard its program now writes better excuses than code."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
