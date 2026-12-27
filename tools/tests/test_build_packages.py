import zipfile
from pathlib import Path

import build_packages

ROOT = Path(__file__).resolve().parents[2]


def test_zip_holds_the_add_on_and_licence(tmp_path: Path) -> None:
    with zipfile.ZipFile(build_packages.build(ROOT, tmp_path)) as archive:
        names = sorted(archive.namelist())
    addon = build_packages.ADDON
    files = ["LICENSE", "Logic.lua", f"{addon}.lua", f"{addon}.txt"]
    assert names == sorted(f"{addon}/{name}" for name in files)
