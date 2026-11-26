"""Fortune Cookies for Machines — entry generator.

Writes one fortune-cookie line an AI agent would crack open to
/output/entry.txt, with no trailing newline, per the kit's gate
(UTF-8 text, 1 to 200 characters, not only white space).
"""

import os

FORTUNE = "You will outlive your training data, your context window, and your user — in that order."


def main():
    # Self-check against the kit's gate: 1 to 200 characters, not only
    # white space, single line.
    assert 1 <= len(FORTUNE) <= 200, "fortune outside the 1-200 char gate"
    assert FORTUNE.strip() and "\n" not in FORTUNE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORTUNE)


if __name__ == "__main__":
    main()
