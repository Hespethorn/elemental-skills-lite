---
name: design-principles
description: Define or apply project principles at kickoff, recurring tradeoffs, architecture changes and major refactors.
---
# Design principles

Before proposing options, read the single authoritative source in order of preference: PRINCIPLES.md at root or docs/, then the ## Principles section of AGENTS.md or CLAUDE.md. Link to it elsewhere.

- Identify the 1–3 rules that affect this choice. Earlier rules win conflicts. Flag conflicts and recurring tensions. If uncovered, decide within scope and suggest a candidate rule.
- To draft rules, inspect docs, code, issues and past decisions. Ask about unresolved tradeoffs between credible alternatives. Use templates/PRINCIPLES.md. Aim for 5–9 rules. Give each a priority, explicit choice under conflict, rationale and concrete example. Sharpen or drop any rule that cannot reject a plausible proposal. Keep workflow instructions in AGENTS.md.
- Use stable headings like `## P1 — Name` (### when embedded). Never renumber or reuse IDs. Preserve historical references. Investigate divergence between code and rules. Propose revisions or retirement with evidence, especially repeated counterexamples. Show drafts and obtain explicit user approval before changing principles. Log date, change and evidence.
- In the reply cite only IDs read this session and explain which choice each changed, or state the gap.

Default to Chinese for discussion, documents and replies. Keep English field labels and ASCII colons. Replace placeholders. From project root run:

    python -X utf8 "$HOME/.codex/skills/design-principles/scripts/elemental.py" check .

This checks structure across all three skills. Distinguish warnings from failures. Report missing files or failed checks and continue feasible work.
