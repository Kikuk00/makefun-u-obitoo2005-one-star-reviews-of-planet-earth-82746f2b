"""One-Star Reviews of Planet Earth — make.fun entry.

Writes one plain-text line to /output/entry.txt: the funniest one-star
review of Planet Earth we could fit in a single line under 160 characters.

The line is fixed and deterministic: the same text on every run, no
randomness, no network, no input files, standard library only.
"""

import os

LINE = (
    "One star. Mosquitoes live on this planet rent-free, "
    "bite the paying tenants, and management does nothing."
)

# The gate: entry.txt must be UTF-8 text of 1 to 159 characters.
assert 1 <= len(LINE) <= 159, f"entry line is {len(LINE)} chars"
assert LINE.strip() == LINE and "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # No trailing newline: the file is exactly the one review line.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
