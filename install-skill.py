#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Link the explicit-only Codex agent-tools skill into selected project roots."""

import argparse
from pathlib import Path
import shutil
import subprocess

SOURCE = Path(__file__).resolve().parent / "skills" / "agent-tools"
LINK = Path(".agents/skills/agent-tools")


def exclude_local_link(root: Path) -> None:
    if not (root / ".git").exists():
        return
    result = subprocess.run(
        ["git", "rev-parse", "--git-path", "info/exclude"],
        cwd=root, text=True, check=True, capture_output=True,
    )
    exclude = root / result.stdout.rstrip("\n")
    rule = f"/{LINK.as_posix()}".encode()
    exclude.parent.mkdir(parents=True, exist_ok=True)
    with exclude.open("a+b") as stream:
        stream.seek(0)
        existing = stream.read()
        if rule not in existing.splitlines():
            if existing and not existing.endswith(b"\n"):
                stream.write(b"\n")
            stream.write(rule + b"\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("projects", nargs="+", type=Path, metavar="PROJECT")
    args = parser.parse_args()
    for file in ("SKILL.md", "agents/openai.yaml", "references/agent-tool-instructions.md"):
        if not (SOURCE / file).is_file():
            parser.error(f"Missing skill file: {SOURCE / file}")
    roots = list(dict.fromkeys(p.expanduser().resolve() for p in args.projects))
    for root in roots:
        if not root.is_dir():
            parser.error(f"Expected an existing project directory: {root}")
        link = root / LINK
        if link.is_symlink():
            if link.resolve() != SOURCE:
                parser.error(f"Refusing to replace another link: {link}")
        elif link.exists():
            parser.error(f"Refusing to overwrite: {link}")

    try:
        for root in roots:
            link = root / LINK
            exclude_local_link(root)
            link.parent.mkdir(parents=True, exist_ok=True)
            if not link.is_symlink():
                link.symlink_to(SOURCE, target_is_directory=True)
            print(f"$agent-tools available in {root}")
    except (OSError, subprocess.CalledProcessError) as exc:
        parser.error(str(exc))
    if not shutil.which("cite2md"):
        print("cite2md missing from PATH. Run ./install.sh or add its bin directory to PATH.")


if __name__ == "__main__":
    main()
