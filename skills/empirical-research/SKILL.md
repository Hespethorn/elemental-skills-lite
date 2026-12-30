---
name: empirical-research
description: Test new proposals, competing approaches and unsupported claims against project goals and principles before costly or irreversible work.
---
# Empirical research

Read PRINCIPLES.md and GOALS.md at root or under docs/. Principles may instead appear under ## Principles in AGENTS.md or CLAUDE.md. If either input is missing, flag it, offer setup and report facts only.

1. State a falsifiable claim with expected metric delta, guardrail limits and applicable IDs. Clarify ambiguous outcomes. Check principles first. A direct conflict can justify rejection or adaptation without testing. Flag gaps. Measure missing baselines first.
2. Set adoption, revision and rejection thresholds before seeing results. Choose the cheapest test capable of overturning the proposal. Try existing evidence, current measurements, a timeboxed disposable prototype, fixed offline comparisons, then authorized shadow or canary tests with rollback criteria. Only consider full implementation after cheaper tests. Seek counterexamples.
3. Record commands, dataset, commit, date, observed target and guardrail values. Separate observations from interpretations. For cheap reversible changes a lookup or measurement and short note suffice. For costly or irreversible work use the full process and obtain human review before implementation.
4. Save templates/research-note.md filled in under existing docs/research/ or research/ (default docs/research/). Cite relevant preexisting IDs like P2 and G1 with spaces around them. Propose evidence-backed amendments without changing principles or goals.
5. Put exactly one English word after **Verdict:** and explain separately. Lead the reply with the decision, evidence, IDs and note path.
   - adopt — forecast impact and specify follow-up measurement.
   - adapt — explain the revision and decisive evidence.
   - reject — identify the decisive fact or rule.
   - ask — present a specific human judgment call after resolving measurable questions.

Optional prefilled draft via the checker below with `research new "title" .` in place of `check .`.

Default to Chinese for discussion, documents and replies. Keep English field labels and ASCII colons. Replace placeholders. From project root run:

    python -X utf8 "$HOME/.codex/skills/empirical-research/scripts/elemental.py" check .

This checks structure across all three skills. Distinguish warnings from failures. Report missing files or failed checks and continue feasible work.
