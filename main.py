"""GPS one-liner entry: writes exactly one joke line to /output/entry.txt.

The program takes no input and needs no network. The harness runs it in a
sandbox and gates /output/entry.txt (UTF-8, 1-200 chars, not only whitespace).
"""

import os

LINE = "You have arrived at your destination. It is a field. I am as surprised as you are."
# One spoken line, no trailing newline: the gate counts the raw bytes.


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
