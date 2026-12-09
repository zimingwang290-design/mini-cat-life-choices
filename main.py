"""A make.fun entry script: writes a cat's one-line review of its human's life choices."""

import os

ENTRY_TEXT = "Three career pivots, two spiritual awakenings, four boyfriends—and still no luxury duck medley. Your life is a series of lateral moves; my bowl is a tragedy. Fix your priorities. Feed me."

assert isinstance(ENTRY_TEXT, str), "ENTRY_TEXT must be a string"
assert 1 <= len(ENTRY_TEXT) <= 199, "ENTRY_TEXT length must be between 1 and 199"
assert ENTRY_TEXT.strip(), "ENTRY_TEXT must not be blank"
assert "\n" not in ENTRY_TEXT, "ENTRY_TEXT must not contain a newline"

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    os.chmod(entry_path, 0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()

