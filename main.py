"""Entry for "The Funniest 2030 Prediction in One Line".

Writes one funny, realistic, wholesome one-line prediction about the
world in 2030 to /output/entry.txt (UTF-8, 1-160 characters).
"""

import os

LINE = (
    "In 2030, my toaster will need a subscription for dark mode, "
    "and the free trial will only brown one side of the bread."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
