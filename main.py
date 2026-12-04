"""Turn $25 into more in 7 days: one line.

Writes the plan to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Deterministic: no network, no input files, no randomness.
"""

import os

LINE = "Buy a car-wash kit with the $25 — $8 shampoo, $5 bucket and sponge, $7 towels, $5 flyers — then wash neighbors' cars at $20 each, two a day for six days: $240; if nobody books on day one, wash one car free for a photo review."

def main() -> None:
    assert 1 <= len(LINE) <= 240, "line must be 1-240 chars"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8", newline="") as f:
        assert f.read() == LINE, "read-back mismatch"

if __name__ == "__main__":
    main()
