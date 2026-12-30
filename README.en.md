![Elemental Skills Lite · Token counts by skill](cover.png)

[中文](README.md) · [Worked example](example/) · [MIT](LICENSE)

Three Codex skills with compact English instructions, Chinese templates and Chinese replies by default. Ask for English when needed.

| Skill | Decision | Upstream → Lite tokens |
|---|---|---:|
| design-principles | Resolve recurring tradeoffs using ranked rules | 1451 → 357 |
| project-goals | Set baselines, targets and guardrails | 1382 → 359 |
| empirical-research | Run the cheapest test that could disprove a proposal | 1737 → 482 |

## Try the checker without installing

[Download v1.0.0](https://github.com/Hespethorn/elemental-skills-lite/releases/tag/v1.0.0), extract it, then run `python demo.py` with Python 3.10+. No API key, model or external dependencies required. The first check passes. The second intentionally fails after a temporary copy cites an undefined goal, G999. The final line should start with `Demo passed`. Original files stay unchanged.

## Install

Use Git and Python 3.10+. Substitute python3 on macOS or Linux. The standard-library installer was tested on Windows.

```sh
git clone https://github.com/Hespethorn/elemental-skills-lite.git
cd elemental-skills-lite
python install.py
python -X utf8 skills/project-goals/scripts/elemental.py check example --strict --as-of 2026-12-30
```

The installer checks for conflicts before copying to ~/.codex/skills or $CODEX_HOME/skills. Use --dest ./trial for a local test. Adjust the PowerShell checker paths for your shell or custom location. To uninstall, move only the three installed folders out of the skills directory.

Start a new Codex session in your project. Try “Use $design-principles and $project-goals to draft rules and metrics for review in English. Identify missing baselines.” Then ask “Use $empirical-research to evaluate caching search results. State rejection criteria before testing.”

Keep the English field labels. The checker validates structure and references. Evidence quality needs separate review. The example uses a fixed date for reproducibility. Omit --as-of on live projects.

## Reproduce the comparison

Run the [measurement commands](README.md#复现数据) with tiktoken 0.9.0. Encoding data may download on first use. count.py reads UTF-8 files with LF normalization and counts o200k_base tokens including frontmatter. Three full SKILL.md files total 4570 → 1198 (73.8% shorter). Description values alone total 214 → 58. This excludes templates, conversation, tool output and replies. Cost, routing accuracy and task success remain unmeasured.

## Credits

Inspired by [Lauren Tan](https://x.com/poteto/status/2137630422595231887). Independent adaptation of [Haobing Chu’s MIT implementation](https://github.com/frankchu91/elemental-agent-skills/tree/0f5c49a581be891b50426ff5b3d81a0001ae62b2). The checker and license are preserved. This edition rewrites the instructions, localizes templates and adds installation and measurement scripts.

