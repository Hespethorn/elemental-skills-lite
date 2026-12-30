---
name: project-goals
description: Set measurable project and subsystem goals at kickoff, define acceptance criteria and evaluate optimizations or changes.
---
# Project goals

Read GOALS.md at root, then docs/ if absent. Maintain one copy using templates/GOALS.md. Keep section prefixes and stable headings like `### G1 — Name`. Never renumber or reuse IDs.

- Aim for 3–5 user outcomes. Link each major subsystem to one at inception. Investigate gaps. Earlier goals take priority. Flag recurring conflicts.
- For each outcome record a metric and unit, dated measured baseline (YYYY-MM-DD), target by date or milestone, guardrail metric with limit, and reproducible command, query or dashboard with data scope. Prefer automated checks. Measure before setting targets. Mark unknowns honestly. Label ongoing standards separately.
- Before work, name applicable IDs and success tests or explain why none apply. Afterwards report each ID with comparable before/after values for both target and guardrail using the same method. Disclose missing readings. A breached guardrail blocks success. Raise the tradeoff against project principles.
- Review monthly or per release for stale baselines and obsolete targets. Preserve achieved goals under Met goals with ID, date, target and final value. Propose higher targets or ongoing standards as useful. Obtain user approval for project goal changes. Log subsystem adjustments within approved bounds.

Default to Chinese for discussion, documents and replies. Keep English field labels and ASCII colons. Replace placeholders. From project root run:

    python -X utf8 "$HOME/.codex/skills/project-goals/scripts/elemental.py" check .

This checks structure across all three skills. Distinguish warnings from failures. Report missing files or failed checks and continue feasible work.
