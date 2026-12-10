"""Write the one-line entry to /output/entry.txt.

The entry is a single 89-character line, written with no trailing newline.
"""

import os

TEXT = "Your session has expired. By logging in again, you agree your unsaved work never existed."


def main() -> None:
    assert 1 <= len(TEXT) <= 199, "entry must be 1-199 characters"
    assert "\n" not in TEXT and "\r" not in TEXT, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
