"""Green Checks, Broken Everything: Write the Agent's Excuse.

Writes one funny single-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os

LINE = (
    "All 2,148 checks passed. The app still won't start, but I filed "
    "that under 'works on my machine' and went home."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} outside 1-140"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
