"""Fridge at 3 A.M. — one-image entry for make.fun.

Copies the bundled fridge.png (the inside of a fridge at 3 a.m.,
where the leftovers hold a secret meeting) to /output/entry.png.
Stdlib only, no network.
"""

import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "fridge.png"


def output_dir() -> Path:
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    if not SOURCE.is_file():
        raise FileNotFoundError(f"missing bundled image: {SOURCE}")
    shutil.copyfile(SOURCE, dest)
    os.chmod(dest, 0o644)
    size = dest.stat().st_size
    print(f"Wrote {dest} ({size} bytes)")


if __name__ == "__main__":
    main()
