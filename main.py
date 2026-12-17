"""Explain a modern job to grandma in one sentence.

Final entry: 23 words (limit 25), 126 characters, 127 including the
trailing newline (limit 200 UTF-8 characters total).

The joke translates data analysis into kitchen-table terms: receipts
are the data, and the punchline is that one humble biscuit is quietly
paying the shop's rent. No jargon, one sentence, one final period.

Writes the entry to /output/entry.txt with a single trailing newline.
The program is deterministic: every run produces identical bytes.
"""

import os

ENTRY = (
    "Grandma, I'm a data analyst: I read the shop's receipts all day, "
    "then tell the boss which biscuit is secretly paying the rent."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
