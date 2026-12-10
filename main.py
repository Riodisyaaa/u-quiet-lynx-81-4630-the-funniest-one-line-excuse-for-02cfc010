"""Funniest one-line excuse for being late.

Writes exactly one line (<=120 chars) to /output/entry.txt.
The excuse is a fixed, hand-written line: deterministic by design.
"""

EXCUSE = "I left on time, but a goose claimed the pavement and I wasn't about to argue with a goose."


def main() -> None:
    # Gate check: one line, 1-120 characters, not only whitespace.
    line = EXCUSE.strip()
    assert "\n" not in line and 1 <= len(line) <= 120
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
