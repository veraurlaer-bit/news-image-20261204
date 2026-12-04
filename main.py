"""Copy the frozen entry image to the grader's output path.

The image is pre-rendered and committed beside this file; this program
only copies its exact bytes to /output/entry.png, using the standard
library alone.
"""

import os
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
DESTINATION = Path("/output/entry.png")


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    data = SOURCE.read_bytes()
    DESTINATION.write_bytes(data)
    os.chmod(DESTINATION, 0o644)
    if DESTINATION.stat().st_size != len(data):
        raise RuntimeError("output size mismatch after copy")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
