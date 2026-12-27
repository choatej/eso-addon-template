import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import init  # noqa: E402


def copy_of_the_template(tmp_path: Path) -> Path:
    for relative in init.tracked(ROOT):
        target = tmp_path / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / relative, target)
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(["git", "-C", str(tmp_path), "add", "-A"], check=True)
    return tmp_path


def test_init_renames_everything(tmp_path: Path) -> None:
    root = copy_of_the_template(tmp_path)
    init.init(root, "CoolThing")
    assert (root / "src/CoolThing/CoolThing.txt").is_file()
    assert not (root / "src/MyAddon").exists()
    assert not (root / "tools/init.py").exists()
    for path in root.rglob("*"):
        if path.is_file() and ".git" not in path.parts:
            assert "myaddon" not in path.read_text(encoding="utf-8").lower(), path


@pytest.mark.parametrize("name", ["ab", "1abc", "My-Addon", "MyAddon"])
def test_bad_names_are_refused(tmp_path: Path, name: str) -> None:
    with pytest.raises(ValueError, match="name must be"):
        init.init(tmp_path, name)
