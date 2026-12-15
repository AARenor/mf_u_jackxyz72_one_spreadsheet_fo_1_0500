"""Write one short make.fun entry text to the output folder."""

import os
import sys

TEXT = "A mark of 82 weighted 0.4 and 91 weighted 0.6. `=SUMPRODUCT(B2:B3,C2:C3)` → 87.4. No helper column, no multiply-then-add down the sheet. Errors: ranges of different sizes give #VALUE!; blank weights count as zero; numbers saved as text count as zero and quietly lower the total."


def output_dir() -> str:
    """Prefer MAKEFUN_OUTPUT_DIR, then OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
