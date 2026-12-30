"""Run a positive and a negative structural check in an isolated directory."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import subprocess
import sys

base = Path(__file__).resolve().parent
cli = base / "skills/project-goals/scripts/elemental.py"

def check(folder, expected, message):
    run = subprocess.run([sys.executable, "-X", "utf8", str(cli), "check", str(folder),
                          "--strict", "--as-of", "2026-12-30"],
                         capture_output=True, encoding="utf-8")
    print(run.stdout.strip())
    if run.returncode != expected or message not in run.stdout:
        raise SystemExit(run.stderr or "Unexpected checker result")

with TemporaryDirectory() as temp:
    project = shutil.copytree(base / "example", Path(temp) / "sample")
    print("1. Valid example")
    check(project, 0, "OK")
    print("2. Replace G1 with an undeclared goal G999 in a temporary copy")
    note = next((project / "research").glob("*.md"))
    note.write_text(note.read_text(encoding="utf-8").replace("G1", "G999"), encoding="utf-8")
    check(project, 1, "unknown ID(s) G999")
    print("Demo passed: the checker caught the broken reference.")
