"""Count complete UTF-8 skill files and their description values (LF normalized)."""
import sys
from pathlib import Path
import tiktoken

enc = tiktoken.get_encoding("o200k_base")
for folder in sys.argv[1:] or ["skills"]:
    total = descriptions = 0
    print(folder, "file / description")
    for name in ("design-principles", "project-goals", "empirical-research"):
        text = (Path(folder) / name / "SKILL.md").read_text(encoding="utf-8")
        desc = next(s for s in text.splitlines() if s.startswith("description: "))
        size = len(enc.encode(text))
        short = len(enc.encode(desc[len("description: "):]))
        print(name, size, short)
        total += size
        descriptions += short
    print("total", total, descriptions)
