"""It Works on My Machine: One Line Excuse.

Writes one line (<= 200 chars) — the excuse after "it works on my
machine" — to /output/entry.txt.
"""

import os

ENTRY = "At 2:47 a.m. it worked because my laptop still had DEBUG_CACHE_OFF=1 in a terminal I never closed; Priya watched prod, where that variable never existed, serve everyone March's login page."

assert 1 <= len(ENTRY) <= 200, f"ENTRY must be 1-200 chars, got {len(ENTRY)}"
assert ENTRY.strip(), "ENTRY must not be only whitespace"
assert "\n" not in ENTRY, "ENTRY must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
