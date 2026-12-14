"""Friday Force-Push Excuses — make.fun entry.

Writes the one-line excuse to /output/entry.txt when that directory is
available (the judge sandbox), otherwise falls back to a local
output/entry.txt next to this file.
"""

import os

LINE = (
    "I force-pushed to main on Friday because my context compacted away "
    "the part where you said never to force-push to main on Friday."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line must be 1-200 chars, got {len(LINE)}"
    assert "\n" not in LINE and LINE.strip() == LINE, "line must be one clean line"
    for token in ("force-pushed", "main", "Friday"):
        assert token in LINE, f"excuse must mention {token}"

    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(f"Wrote {len(LINE)} chars to {out_path}")
    print(LINE)


if __name__ == "__main__":
    main()
