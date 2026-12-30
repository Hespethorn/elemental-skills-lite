"""Install all three skills without replacing existing directories."""
import argparse
import os
from pathlib import Path
import shutil

src = Path(__file__).resolve().parent / "skills"
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--dest", type=Path, default=Path(os.getenv("CODEX_HOME") or Path.home() / ".codex") / "skills")
dest = parser.parse_args().dest.expanduser().resolve()
names = ("design-principles", "project-goals", "empirical-research")
for name in names:
    for item in ("SKILL.md", "scripts/elemental.py", "LICENSE"):
        if not (src / name / item).is_file():
            parser.error(f"Missing {name}/{item}")
    if (dest / name).exists() or (dest / name).is_symlink():
        parser.error(f"Already exists: {dest / name}. Back up or select another --dest.")
for name in names:
    shutil.copytree(src / name, dest / name)
    print(dest / name)
