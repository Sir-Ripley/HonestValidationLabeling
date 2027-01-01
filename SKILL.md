---
name: honest-validation-labeling
description: Label research and product claims with honest provenance - team fit vs independently validated, sample, method - so marketing never outruns evidence. Use for research SaaS, benchmarks, and scoreboards.
version: 1.0
---

# Honest Validation Labeling

The fastest way to lose a technical audience is a claim that outruns
its evidence. The fix is not modesty; it is provenance, attached to
every number: who measured, on what sample, by what method, validated
by whom. From publishing research results next to the models they
compete with.

## Check your claims

```bash
python3 scripts/label_check.py claims.txt
```

Flags superlatives and percentages missing a provenance label. Every
flagged line gets a label or gets cut.

## The label taxonomy

- **Team fit** - your own fitting/measurement, not independently
  validated. Say so in the same breath as the number.
- **Independently validated** - a third party reproduced it. Name them.
- **Measured on <sample>** - the dataset and size, always. A median
  without an N is a rumor.
- **Illustrative** - demo numbers, synthetic data, worked examples.
- **Prose only** - a claim with no code, method, or output behind it.
  Relabel, build it, or remove it; never let it sit dressed as a result.

## Scoreboard design

Show competitors' numbers beside yours, computed the same way, on the
same sample, with the heavy tail disclosed (mean and median, pinned or
failed cases counted). A result that is second of four, honestly
labeled, earns more trust than a cherry-picked first. Never recompute
published numbers to make them agree; if they do not reproduce, stop
and report the discrepancy.

## Where labels live

Landing page, docs, API responses, MCP tool results, pricing page.
Agents and journalists repeat the easiest version; make the labeled
version the easiest to copy. Validation status is a field in your data,
not a footnote in your PDF.

## Platform compatibility

macOS, Windows, and Linux. The bundled script is Python 3 standard
library only - no pip installs. On Windows use `python` or `py -3`
instead of `python3`, and quote paths with spaces.

## Package completeness

Everything this skill needs is bundled in the package: SKILL.md, the
script under `scripts/`, and a smoke test under `tests/` you can run
before first use (`python3 tests/test_smoke.py`). No code is downloaded
from outside the package. If a bundled file is missing, stop and report
the incomplete package instead of fetching a substitute.

## Agent and device compatibility

- **Agents:** plain Markdown instructions + Python scripts, so any agent
  that can read files and run shell commands can use this skill (Muse,
  Muse Code, Gemini CLI, Antigravity, Codex-style agents, or a human in
  a terminal). No vendor-specific tool calls are required.
- **Devices/OS:** Windows, macOS, Linux. Python 3.9+, standard library
  only, no pip installs, no admin rights. Windows: `py -3` or `python`;
  macOS/Linux: `python3`.
- **Ease of use:** run `python3 tests/test_smoke.py` first to confirm the
  package works on your machine, then follow the workflow top to bottom.
  Scripts print plain-language results and use exit codes (0 = ok) so
  agents can branch on them.

## Best practices

Label at the claim, not in a footnote; state sample size and who ran the fit; publish the heavy tail, not just the median; update labels when validation improves.
