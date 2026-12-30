# Implementation Plan: Join choppy sentences when editing

**Branch**: `claude/awesome-cray-1l5j13` | **Date**: 2026-12-30 | **Spec**: [spec.md](spec.md)

## Summary

Widen B13 with the choppy form, replace its fix, and lead to it from the paragraph check in `references/writing-workflow.md`. Markdown and one contract test only.

## Design decisions

| Decision | Reason | Rejected |
|---|---|---|
| Widen B13 | `AGENTS.md` allows a new pattern only when no current one implies it, and B13 already owns sentence rhythm | A new pattern B19 |
| Name the relation that allows joining | An editor can check a relation against the source, and it stops guessing | "Every sentence 125% longer" or "five sentences into four": a numeric target invites padding, the error of V9 and V11 |
| A pointer in the workflow, not a copy of the rule | Each pattern has one canonical source | Repeating the rule in the workflow |
| Pay for the pointer by removing the closing note about EW01–EW16 | The whole-article route has no free byte, and that note is for maintainers; the cases stay in `calibration/test-cases.md` | Raising the budget |
| `SKILL.md` unchanged | It has no free byte and its lookup row already names "nhịp" | A new lookup row before a run shows it is needed |

## Constitution Check

| Principle or gate | How the plan meets it | Status |
|---|---|---|
| I. Vietnamese evidence first | B13 keeps its four fields; the frequency claim is labelled as unmeasured | Pass |
| II. Meaning before polish | Joining needs a relation found in the source; both directions are compared | Pass |
| III. Shared rules apart from profiles | Rhythm stays in the blog profile; the technical profile states its limit | Pass |
| IV. Labelled evidence | A calibration entry comes with the change; no threshold | Pass |
| V. Self-standing Markdown skill | No script or service | Pass |
| Gate 1: a red case first | The contract test is written first and fails on the old text | Pass |
| Gate 3: behavioral report | Model run approved on 2026-12-30; result in `docs/benchmarks.md` | See the result |

## Files

```text
profiles/personal-blog/rules.md        # B13, B4
profiles/enterprise-technical/rules.md # rhythm note
references/writing-workflow.md         # pointer in the paragraph check
docs/patterns.md                       # B13 and B4 titles
calibration/LOG.md                     # evidence and decision
calibration/test-cases.md              # CS01–CS12, CK01–CK08
tests/test_skill_contract.py           # B13 contract
```

## Verification

1. `python3 scripts/validate-package.py`, `python3 scripts/route_budget.py`, `python3 scripts/package-plugin.py` and the test suite.
2. Before release: each case CS01–CS12 and CK01–CK08 once per model, every output read. This is a quick check, not a measured rate. Fio gave the go on 2026-12-30.
