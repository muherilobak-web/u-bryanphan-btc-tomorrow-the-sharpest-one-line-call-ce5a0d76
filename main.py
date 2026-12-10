"""BTC Tomorrow: The Sharpest One-Line Call.

Writes a single one-sentence BTC/USD close call for tomorrow to
entry.txt in the output directory named by MAKEFUN_OUTPUT_DIR.
Deterministic, no network, no other output.
"""

import os

LINE = (
    "Bitcoin closes tomorrow at $51,200 as the Fed's 25bp rate hike to 4.25% "
    "removes the uncertainty that capped BTC below $50,680 resistance."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
