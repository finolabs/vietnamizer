# Implementation Plan: Over-precise locations in comments, and swapped speaker and listener

**Branch**: `spec/041-review-locators` | **Date**: 2026-12-05 | **Spec**: [spec.md](spec.md)

## Summary

Add pattern B18 to the blog profile, extend B4 to a comment's repeating last sentence, add pattern V26 for swapped speaker and listener, and make them reachable from the lookup table in `SKILL.md`. Add twenty-two calibration cases and move the stated pattern count from 55 to 57. The whole spec is implemented in one pass, then reviewed and tested once. The exact draft text, the cases and the scoring are in [contracts/review-locators.md](contracts/review-locators.md).

## Technical Context

- **Form**: Markdown skill text, plus Python standard library for the existing tests and maintainer tools. No new dependency, script or package file.
- **Budget**: measured on `617410d`, every route has at most 22 bytes free, so the new words in `SKILL.md` must be paid for by tightening its existing text. Profile rules and `references/sentence-structure.md` are not part of any budgeted route. The blog profile has 153 of 320 lines.
- **Existing tools reused**: the runner and scorer of specs 038 and 040 (`.finolabs/harness-040/`, outside Git, and `benchmarks/holdout_036.py`).

## Design decisions

| Decision | Reason | Rejected |
|---|---|---|
| A B pattern in the blog profile | Whether a location is needed depends on genre and reader, which constitution III keeps out of the V series | A V pattern: it would also apply to contracts, reviews and manuals |
| A new pattern instead of widening K6 | K6 is about how a document was made and covers technical documents only | Widening K6 form 4 |
| B4 widened for last sentences | B4 already removes endings that repeat; this is one more sign of the same error | A separate pattern B19 |
| V26 as a V pattern, next to V18 | A swapped role is wrong in every admitted genre and can be checked against the context | Widening B15: it covers choice and consistency of address, applies to one profile, and calls itself the riskiest place in the skill |
| One trigger phrase per new pattern in the lookup table | The failing session loaded the skill but nothing led it to a rule; a rule nobody opens changes nothing | A scan step on every edit, which failed in specs 036 and 037 |
| No threshold | `AGENTS.md` forbids a number that no corpus supports | "At most one location per comment" |

## Constitution Check

| Principle or gate | How the plan meets it | Status |
|---|---|---|
| I. Vietnamese evidence first | B18 and V26 have all four fields; B18 labels its observation as unmeasured and V26 cites a source or an inference label (FR-016) | Pass |
| II. Meaning before polish | The fix uses supplied content only; a location whose content is unknown stays, and so does a pronoun whose doer is unknown | Pass |
| III. Shared rules apart from profiles | B18 sits in the blog profile and V26 in the V catalog; inventory and count change together | Pass |
| IV. Labelled evidence | `calibration/LOG.md` records a synthetic pair per rule, the label source and Fio's decisions | Pass, as a recorded owner decision |
| V. Self-standing Markdown skill | No script or service added | Pass |
| Gate 1: a red case first | The cases and the changed count tests are written first in the pass. The 0.16.4 arm of the single run shows which error cases fail without the rule | Pass |
| Gate 2: reviewable deliverable with its own verification | The pass is one deliverable with the one verification below | Pass |
| Gate 3: behavioral report | Fixes, damaged keep cases, failed runs, time and cost go to `docs/benchmarks.md` | Planned |
| Gate 5: pre-release list | Runs at release, outside this spec | n/a |

## Files

```text
profiles/personal-blog/rules.md        # B18, B4 extension, B15 boundary sentence, B1–B18
references/sentence-structure.md       # V26
profiles/enterprise-technical/rules.md # V range in a heading
SKILL.md                               # two lookup rows, 57 patterns, V and B ranges, tightened wording
calibration/test-cases.md              # RL01–RL13, PN01–PN09
calibration/LOG.md                     # one evidence and decision entry per rule
docs/patterns.md, README.md, docs/architecture.md, docs/usage.md, docs/sources.md (also the V26 source),
references/style-resolution.md, AGENTS.md   # count and range
tests/test_distribution.py             # 57 headings
docs/benchmarks.md                     # result of the model run
```

A search for `B17`, `V25` and `55 pattern` outside `specs/`, the changelog and the calibration log finds any other place that states the old count. The version and changelog change at release, not here.

## One pass, one verification

Fio chose this on 05/12/2026, so `speckit-tasks` does not run and there is no `tasks.md`. It also meets the depth gate: one small text change with known readers, no migration, dependency or security boundary.

**Implement**, in one go: the cases and count test, B18, B4 and V26, the `SKILL.md` rows, the calibration entries, then the docs.

**Verify once**, after everything is written:

1. Static checks: `python3 -B scripts/validate-package.py`, `python3 scripts/route_budget.py`, and the test modules `tests.test_distribution`, `tests.test_skill_contract` and `tests.test_route_budget`, at most two modules per command.
2. Independent review of the whole diff, including whether B18 or V26 could harm a text its **Không flag** does not name. Fixes go in together.
3. The model run on the reviewed commit, through the heavy-job lock:

| Set | Arms | Runs |
|---|---|---|
| RL01–RL05 and PN01–PN04, 10 runs per model | 0.16.4 and candidate | 360 |
| RL06–RL13 and PN05–PN09, 10 runs per model | candidate | 260 |
| D11–D34, 2 runs per model | 0.16.4 and candidate | 192 |
| **Total** | | **812** |

Spec 040 estimated $98 for about 560 runs, so this run is about $142 at the same cost per run. The new cases are much shorter than the articles, which should bring it lower, but that is not measured. Fio approves the spend before it starts. A miss goes to Fio with the numbers (FR-011); a text change after the run makes the affected results stale.

Push, pull request, merge and release follow Fio's go. The pull request needs the posted reviews that `AGENTS.md` names.

## Open decisions

None. The spend approval is an authority step, not a design question.
