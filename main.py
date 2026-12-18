"""Late-to-work excuse: writes one line to /output/entry.txt."""

import os

LINE = ("My alarm and I are in a committed relationship, but this morning "
        "we both agreed to see other people: sleep.")


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 160, "the excuse must fit 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
