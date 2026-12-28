"""Turn the template into a new add-on. Run once, from the new repository:

    python3 tools/init.py CoolAddon

It renames `MyAddon` everywhere, resets the project docs, and deletes itself and its test.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

PLACEHOLDER = "MyAddon"
TEMPLATE_REPO = "eso-addon-template"
NAME = re.compile(r"^[A-Za-z][A-Za-z0-9]{2,}$")
# Removed from the new project: this script and its test.
OWN_FILES = ("tools/init.py", "tools/tests/test_init.py")

README = """# {name}

An Elder Scrolls Online add-on.

## Install

From a checkout, `task deploy`, then `/reloadui` in game.

## Development

See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
"""


def rename(text: str, name: str) -> str:
    text = text.replace(PLACEHOLDER, name).replace(PLACEHOLDER.lower(), name.lower())
    return text.replace(TEMPLATE_REPO, name)


def tracked(root: Path) -> list[str]:
    result = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"], check=True, capture_output=True, text=True
    )
    return [path for path in result.stdout.split("\0") if path]


def init(root: Path, name: str) -> None:
    if not NAME.match(name) or name == PLACEHOLDER:
        raise ValueError("the name must be 3 or more letters and digits, starting with a letter")
    if not (root / "src" / PLACEHOLDER).is_dir():
        raise ValueError("already initialised: there is no src/MyAddon")
    for relative in tracked(root):
        path = root / relative
        if relative in OWN_FILES:
            path.unlink()
            continue
        data = path.read_bytes()
        try:
            new = rename(data.decode("utf-8"), name).encode("utf-8")
        except UnicodeDecodeError:
            new = data
        target = root / rename(relative, name)
        if new != data or target != path:
            target.parent.mkdir(parents=True, exist_ok=True)
            path.rename(target)
            target.write_bytes(new)
    old = root / "src" / PLACEHOLDER
    if old.is_dir() and not any(old.iterdir()):
        old.rmdir()
    (root / "README.md").write_text(README.format(name=name), encoding="utf-8")


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print("usage: python3 tools/init.py <AddonName>", file=sys.stderr)
        return 2
    try:
        init(Path(__file__).resolve().parents[1], argv[0])
    except ValueError as error:
        print(f"init: {error}", file=sys.stderr)
        return 1
    print(f"init: this is now {argv[0]}. Run `task check`, then commit.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
