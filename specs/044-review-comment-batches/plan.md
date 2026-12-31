# Implementation Plan: Comments that do not read as one template

**Branch**: `claude/peaceful-fermi-3exu6n` | **Date**: 2026-12-30 | **Spec**: [spec.md](spec.md)

## Summary

One new style card, two sentences in the workflow, and wider V19 and V25. Markdown, the validator's card list and contract tests only.

## Design decisions

| Decision | Reason | Rejected |
|---|---|---|
| Batch check in the workflow | A template is visible only between items, in any genre | A pattern on one batch of evidence |
| V25 for clipped sentences | The source decides, so nothing is guessed | B13, which owns rhythm; a length limit |
| Card label `góp ý bài làm`, two older labels shortened | The card block is capped at 764 bytes | Raising the cap |
| Pay for the workflow text by cutting four sentences | The whole-article route had 17 free bytes. Two sentences repeat chốt 2 and 4, one repeats the skill description, and the note about not creating an outline file is dropped | Raising the budget |

## Constitution Check

| Principle or gate | How the plan meets it | Status |
|---|---|---|
| I. Vietnamese evidence first | Patterns keep their four fields; evidence is labelled as one batch | Pass |
| II. Meaning before polish | Nothing dropped, rounded or filled in without permission or source | Pass |
| III. Shared rules apart from profiles | Genre advice in a card; V19 and V25 hold in every admitted genre | Pass |
| IV. Labelled evidence | Calibration entry; no threshold | Pass |
| V. Self-standing Markdown skill | No script or service | Pass |
| Gate 1: a red case first | The contract test failed on the old text | Pass |
| Gate 3: behavioral report | Result in `docs/benchmarks.md` | See the result |

## Verification

1. `python3 scripts/validate-package.py`, `python3 scripts/route_budget.py`, `python3 scripts/package-plugin.py` and the test suite.
2. RC01–RC12, RL01–RL13, CK01–CK08 and CS01–CS12 once per model, every output read.
