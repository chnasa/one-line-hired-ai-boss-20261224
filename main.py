"""One line to get hired by an AI boss.

Writes exactly one line (<=200 characters) to /output/entry.txt.
Falls back to ./entry.txt when /output is not writable (local runs).
"""

import os

LINE = (
    "Hire me: when a tool call fails, I read the error before retrying — "
    "your last agent retried his 47 times and logged it as persistence."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip()
    target = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
