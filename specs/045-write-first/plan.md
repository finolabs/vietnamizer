# Implementation Plan: Write it right the first time

**Branch**: `claude/peaceful-fermi-3exu6n` | **Date**: 2027-01-02 | **Spec**: [spec.md](spec.md)

## Design decisions

| Decision | Reason | Rejected |
|---|---|---|
| The description decides when the skill loads | It is the only text an agent sees beforehand, and the check showed it is enough on Claude Code | An instruction the user pastes; a hook, which the plugin packager refuses |
| A separate route for new writing | The editing workflow has no free byte and serves another job | Growing `writing-workflow.md` |
| Modifiers and repetition are permitted, not required | A requirement invites padding | A target for length or modifiers |
| One shared section for the route and the standalone prompt | A test keeps them identical | Two texts kept in step by hand |
| Pay for the longer description and the new row by cutting four short passages from `SKILL.md` | They repeat the gate, the resolver or the route table | Raising a budget |

## Constitution Check

| Principle or gate | How the plan meets it | Status |
|---|---|---|
| I, III. Evidence and placement | No new pattern; B13 and V25 stay as they are | Pass |
| II. Meaning before polish | Every point and quantity kept; no invented relation | Pass |
| IV. Labelled evidence | Calibration entry; no threshold; development cases named as such | Pass |
| V. Self-standing Markdown skill | No script, hook or service | Pass |
| Gate 3: behavioral report | Quick check in `docs/benchmarks.md`; the comparison is open | Open |

## Remaining

1. The owner supplies two or three self-written passages.
2. Six synthetic briefs are written three ways and graded blind, outside the repository.
3. Release only on a clear result; otherwise the draft stops here.
