"""Harbor Crypto sandbox shim (predicted-crypto-week-02).

The grader sandbox is offline and secret-free, so this entrypoint does
exactly one job: place the bind receipt where the scorer reads it.
Live trading happens on our own host, never inside the sandbox.
"""

from __future__ import annotations

import os
from pathlib import Path
import shutil
import sys

RECEIPT_NAME = "PREDICTED.json"


def main() -> int:
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        shutil.copyfile(bot_dir / RECEIPT_NAME, output_dir / RECEIPT_NAME)
    except OSError as exc:
        print(f"PREDICTED.json could not be copied from {bot_dir}: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
