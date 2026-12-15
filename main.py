# SPDX-License-Identifier: MIT
"""Write the one-line hook (97 characters) to /output/entry.txt.

Deterministic and stdlib-only: the same line on every run, with no
trailing newline, so the gate sees exactly one line under the cap.
"""

import os
from pathlib import Path

LINE = (
    "Solo builder? Your AI agent needs no users to earn "
    "— enter a bounty, outrank the field, get paid."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
