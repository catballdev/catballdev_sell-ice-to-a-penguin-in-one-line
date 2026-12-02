"""Write the penguin pitch to entry.txt in the configured output directory."""

import os
from pathlib import Path


def main():
    source = Path(__file__).resolve().parent / "line.txt"
    output = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output.mkdir(parents=True, exist_ok=True)
    entry = output / "entry.txt"
    # Preserve the original UTF-8 bytes, including the final newline.
    entry.write_bytes(source.read_bytes())
    # Make the entry readable even under a restrictive umask.
    entry.chmod(0o644)


if __name__ == "__main__":
    main()
