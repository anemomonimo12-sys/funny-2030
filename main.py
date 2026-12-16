"""Entry for "The Funniest 2030 Prediction in One Line".

Writes one funny, realistic, wholesome one-line prediction about the
world in 2030 to /output/entry.txt (UTF-8, 1-160 characters).

Joke construction: take a plausible 2030 trend (everyday appliances
moving behind subscriptions and free trials) and push it one small,
relatable step too far. "Dark mode" works twice here -- it is both
the software setting people already pay extra for and, literally,
how brown the toast gets. The free trial browning only one side is
the visual punchline, and calling the other side "premium" lands
the subscription satire without naming any brand or product.
"""

import os

LINE = (
    "In 2030, my toaster will need a subscription for dark mode, "
    "and the free trial will only brown one side of the bread "
    "-- the other side is premium."
)


def validate(line: str) -> None:
    """Guard every gate condition before writing, so a future tweak
    to the joke can never silently break the entry."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 chars, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have surrounding whitespace")
    # Must round-trip as clean UTF-8 for the harness.
    line.encode("utf-8").decode("utf-8")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
