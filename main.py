"""Write one Bitcoin price call for tomorrow to /output/entry.txt.

One exact price in USD for the Binance BTC/USDT daily close at 00:00 UTC
on 2026-12-07, plus one sentence of concrete reasoning. Deterministic:
the same text, byte for byte, on every run. No network, no randomness.
The line must be exactly one line: no internal newline, no trailing
whitespace.

The call, made 2026-12-06 ~13:50 UTC with Bitcoin at $45,791, up 9% on
the day (24h range $42,076-$47,107): $46,800. The breakout above
$45,000 held, so buyers keep pressing into the midnight close before
profit-taking bites.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 280

PRICE = "$46,800"
REASON = (
    "Bitcoin ripped 9% to $45,800 and held above the $45,000 breakout, "
    "so buyers keep pressing into the midnight close before "
    "profit-taking bites."
)

LINE = PRICE + ". " + REASON + "\n"


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 280 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")
    if "\n" in text.rstrip("\n"):
        raise ValueError("line must be a single line")
    if text.rstrip("\n") != text.rstrip():
        raise ValueError("line must not have trailing whitespace")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    validate_line(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
