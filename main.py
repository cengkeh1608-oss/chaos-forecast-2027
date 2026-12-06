import os

LINE = (
    "2027's bank run takes 11 minutes: 2.3 million people empty their "
    "accounts by app before the bank calls it 'scheduled maintenance'."
)


def main():
    # Gate self-check: /output/entry.txt must be UTF-8, 1-140 characters,
    # and not only white space.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} characters, gate is 1-140"
    assert LINE.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
