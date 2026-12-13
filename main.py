"""Fridge-light one-liner for the make.fun 3 a.m. leftover bounty."""

import os

LINE = (
    "At 3 a.m. she's levelling her brother's birthday cake "
    "'so it looks untouched,' will blame him at breakfast "
    "for eating it, and I just provide the spotlight."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line is {len(LINE)} characters; limit is 160")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
