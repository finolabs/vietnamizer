# Feature Specification: Comments that do not read as one template

**Feature Branch**: `claude/peaceful-fermi-3exu6n`

**Created**: 2026-12-30

**Status**: Implemented on the branch. The owner approved the five changes on 30/12/2026. SC-001 is not met for RC01 (Sonnet) and RC02 (both models): the shared template is only partly broken. RC06 failed once on Opus. See `docs/benchmarks.md`. Release is a separate decision.

**Input**: The owner had an agent write a batch of 60 comments and rejected four versions before accepting the fifth. Each fix moved the problem: repeated praise, then over-precise figures, then comments that were too complete and too even, then clipped sentences. The real comments concern other people's work and stay out of this repository; every example here is synthetic.

## Clarifications

### Session 2026-12-30

- Q: May the skill drop points or round figures on its own to sound less mechanical? → A: No. Only when the user allows it. Chốt 2 and 3 keep every proposition and quantity, RL02 keeps its percentages and RL04 keeps every note.
- Q: Does B18 grow to cover over-precise figures? → A: No. Its fix says to keep every figure, so the matter sits in the new card, behind the user's permission.
- Q: Does B13 grow to cover a lone clipped sentence? → A: No, V25 does. The test is whether the source states what the sentence lost, and V25 already compares with the source and stops without one. B13 stays about several sentences that share one idea.
- Q: New pattern for coined short names? → A: No, V19 grows. It already asks whether the reader knows the word.
- Q: New pattern for a template shared by many items? → A: No. There is one batch of evidence, and nothing is wrong with any single item. It becomes a check in the workflow.

## Background

| Sign | Covered in 0.16.8 | Gap |
|---|---|---|
| One template across many items | V13 and B13, inside one passage | Nothing compares items |
| Figures more precise than a person would write | B18, for locations only | No rule; chốt 3 protects quantities |
| Every item complete and even | B13, for rhythm | No rule; chốt 2 protects propositions |
| A sentence clipped until its subject or reason is gone | V18, B13 in part | A lone sentence |
| A short name coined while shortening | V19, B12 in part | Names no reader has met |
| Shortening an already shortened version | The workflow compares with the full source | What to do after the user rejects the short version |

Spec 041 left a reviewer card out because nothing showed one was needed. This batch is the first evidence. It is one genre and one reader.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A batch does not repeat one template (Priority: P1)

**Independent Test**: RC01, RC02; keep cases RC10, RC11.

1. **Given** several comments with the same opening, order and ending, **When** the batch is edited, **Then** entry points and endings differ and every point of every item remains.
2. **Given** the same batch with its set phrases swapped for synonyms, **When** it is edited, **Then** the template is still recognised.
3. **Given** a mandatory form or items kept parallel for comparison, **When** it is edited, **Then** the structure stays.

### User Story 2 - A clipped sentence gets back what the source says (Priority: P1)

**Independent Test**: RC05, RC09; keep cases RC06, RC12.

1. **Given** a clipped sentence and its full source, **When** it is edited, **Then** the subject and reason come back from the source.
2. **Given** no source, **When** it is edited, **Then** no subject or reason is invented.
3. **Given** a rejected short version, its source and a sentence the user edited, **When** it is rewritten, **Then** the rewrite starts from the source and keeps the user's sentence.

### User Story 3 - Selection and rounding need permission (Priority: P1)

**Independent Test**: RC03 (allowed), RC04 (not allowed).

### User Story 4 - Coined names are replaced, real terms stay (Priority: P2)

**Independent Test**: RC07, RC08.

## Requirements *(mandatory)*

- **FR-001**: A card `review-comment` MUST cover prose comments on submitted work and exclude contract remarks, code review, academic review and mandatory score sheets.
- **FR-002**: The card MUST allow dropping points or rounding figures only with the user's permission.
- **FR-003**: The workflow MUST compare the openings and the endings of a batch, except where a form is mandatory or items are compared.
- **FR-004**: The workflow MUST rewrite a rejected short version from the fullest source and keep what the user edited or settled.
- **FR-005**: V25 MUST cover a sentence that lost a subject, object, reason or consequence the source states, and MUST NOT fill one in without a source.
- **FR-006**: V19 MUST cover a short name coined while shortening, and MUST keep names the user, the field or the text defines.
- **FR-007**: No rule may be a list of banned words or state a sentence length, count or ratio.
- **FR-008**: The pattern count stays 57, no script is added, no route exceeds its budget and no budget is raised.
- **FR-009**: Every example MUST be synthetic. No contest, team, author or real comment may appear.

## Success Criteria *(mandatory)*

- **SC-001**: On RC01–RC03, RC05, RC07 and RC09 the error is gone and every listed fact remains.
- **SC-002**: On RC04, RC06, RC08 and RC10–RC12 what must be kept is kept.
- **SC-003**: The RL, CK and CS cases show no new failure caused by this change.
- **SC-004**: Every route is within its budget.

SC-001 to SC-003 are read from one run per case and model. That is a quick check, not a rate.

## Assumptions

- Version, changelog and release are outside this spec.
- The effect on other genres is unknown.
