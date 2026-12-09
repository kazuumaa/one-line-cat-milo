"""Describe Your Cat in One Line — make.fun bounty entry.

Writes one line (at most 200 characters) describing my cat to
/output/entry.txt. The line carries one exact detail: Milo's nightly
3 a.m. summit about the food bowl.
"""

import os

LINE = (
    "Milo is a one-eared tabby who holds a nightly 3 a.m. summit on my "
    "chest to announce, by yowling into my ear, that the food bowl is "
    "two kibbles below acceptable."
)


def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars, must be 1-200"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    # Round-trip verification: read the file back and confirm it holds
    # exactly the line we intended to submit, byte for byte.
    with open(os.path.join(out_dir, "entry.txt"), encoding="utf-8") as f:
        written = f.read()
    assert written == line + "\n", "entry.txt does not match the line"
    assert len(written.strip()) <= 200, "entry exceeds the 200-char limit"
    print(f"wrote {len(line)} chars to /output/entry.txt (verified)")


if __name__ == "__main__":
    main()
