"""Build the add-on zip into `dist/`, from the add-on folder in `src/` and the licence.

python3 tools/scripts/build_packages.py
"""

from __future__ import annotations

import sys
import zipfile
from pathlib import Path

from check_hygiene import parse_manifest

ADDON = "MyAddon"


def build(root: Path, out: Path) -> Path:
    folder = root / "src" / ADDON
    manifest = folder / f"{ADDON}.txt"
    directives, listed = parse_manifest(manifest.read_text(encoding="utf-8"))
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{ADDON}-{directives['Version']}.zip"
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as archive:
        # Only what the manifest names, so a stray file is never shipped.
        for name in [manifest.name, *listed]:
            archive.write(folder / name, f"{ADDON}/{name}")
        archive.write(root / "LICENSE", f"{ADDON}/LICENSE")
    return path


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    print(f"built {build(root, root / 'dist').relative_to(root)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
