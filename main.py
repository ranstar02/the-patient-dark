"""Write the final boss name "The Patient Dark" to entry.txt.

The name is the darkness that waited the whole game for the player and is
finally done waiting: three words, ominous, memorable, and free of tired
fantasy name parts.
"""

import os
import sys
from pathlib import Path

NAME = "The Patient Dark"
OUTPUT_FILE = "entry.txt"


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / OUTPUT_FILE).write_text(NAME + "\n", encoding="utf-8")
    print("Wrote entry.txt: The Patient Dark")
    return 0


if __name__ == "__main__":
    sys.exit(main())
