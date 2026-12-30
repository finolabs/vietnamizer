# Feature Specification: Join choppy sentences when editing

**Feature Branch**: `claude/awesome-cray-1l5j13`

**Created**: 2026-12-30

**Status**: Draft. Fio asked for this spec and the B13 change on 30/12/2026, after agreeing on the approach. No model run has been made.

**Input**: Fio, 30/12/2026: "thường AI slop trong văn sẽ bị là 'câu văn quá ngắn, cụt lũn'", and later: "vietnamizer là biên tập lại một nội dung sẵn có mà agent đã viết [...] việc giảm số câu là hợp lý nếu bản thân cái nội dung truyền đạt vẫn giữ được trọn vẹn trong khi câu văn sẽ dài và tự nhiên giống người viết hơn."

## Clarifications

### Session 2026-12-30

- Q: Must each sentence become 125% of its original length? → A: No. The first idea was to lengthen every sentence by 125% while the total length stays the same. That is the same as leaving 80% of the sentences, so the work is joining sentences, not lengthening them. The ratio is not a target in the skill: a passage of fragments may need more joining and a sound passage none (agent proposed and named it in the plan Fio told it to write; basis: chốt 4 bans length ratios as a standard, and constitution IV requires a holdout for any threshold).
- Q: What limits the joining? → A: The content must survive whole (Fio). The original text is available, so it is compared in both directions.
- Q: New pattern or B13? → A: Widen B13 (Fio: "Viết spec và sửa B13").

## Background

B13 covers sentences of nearly equal length. It does not name a passage whose single line of thought is chopped into many short sentences, and its fix even advises "tách một ý ra thành câu cụt", which can produce that error. Nearby rules cover other things:

| Rule | What it covers | Why it misses |
|---|---|---|
| V12 | Connectives repeated at the start of sentences | A choppy passage often has no connective at all |
| V13 | Every sentence opening with the same kind of subject | Its fix reorders a sentence, it does not join any |
| V14 | A noun phrase standing alone as a sentence | Choppy sentences are usually complete |
| "Phân biệt câu ngắn có chủ ý với câu thiếu từ" | A short sentence that lacks a word | Nothing is missing inside each sentence |

That choppy sentences are common in AI text is Fio's observation. It has not been measured, and the rule text says so.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A choppy draft reads as connected prose (Priority: P1)

A person gives Vietnamizer a draft in which one line of thought is split into many short sentences. The edited text joins the sentences that belong together, and nothing else about the content changes.

**Why this priority**: it is the requested change.

**Independent Test**: cases CS01–CS05 in `calibration/test-cases.md`.

**Acceptance Scenarios**:

1. **Given** short adjacent sentences about the same thing, **When** the text is edited, **Then** they are joined, the repeated subject is dropped, and every fact, number, condition and degree of certainty remains.
2. **Given** short sentences whose cause, contrast, condition or order is clear in the source, **When** they are joined, **Then** the connective states that same relation.

### User Story 2 - Deliberate short sentences survive (Priority: P1)

A person whose text uses short sentences on purpose gets them back unchanged.

**Why this priority**: without it the rule damages correct text, which stopped specs 036 and 037.

**Independent Test**: cases CS06–CS12.

**Acceptance Scenarios**:

1. **Given** a short sentence that closes, stresses or turns an argument, a chat message, a step list, or a voice sample with short sentences, **When** the text is edited, **Then** the short sentences stay.
2. **Given** two short sentences whose relation the source does not state, **When** the text is edited, **Then** no cause or contrast is added.

### User Story 3 - A paragraph does not end by repeating itself (Priority: P2)

A paragraph or message in the draft ends with a clipped sentence that only repeats what was said, or drops in a side note. The edited text ends on the last real point.

**Why this priority**: it is the other clipped-sentence habit Fio reported, on 15/11/2026, and B4 covered it only in review comments.

**Independent Test**: cases CK01–CK08.

**Acceptance Scenarios**:

1. **Given** a closing sentence that adds no fact, reason, attitude or emphasis, **When** the text is edited, **Then** it is removed.
2. **Given** a clipped side note that carries information, **When** the text is edited, **Then** the information moves into the sentence it belongs to and is never dropped.
3. **Given** a short closing sentence with a new point, an attitude or stated emphasis, **When** the text is edited, **Then** it stays.

### Edge Cases

- Joining everything gives one overlong sentence: stop where the thought turns. V18 covers a sentence whose relations become unclear.
- A whole draft is choppy: that alone does not prove a personal voice. A sample, the user's words or the function of the sentence does.
- A chosen card asks for short sentences (`work-coordination`, `customer-reply`): the card's rhythm stands.
- Technical and business documents: the rule applies to explanatory prose only, not to parallel items.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: B13 MUST name the choppy form: adjacent short sentences about the same thing, or with a relation already clear in the source, each holding one piece of a single thought.
- **FR-002**: The B13 fix MUST join by dropping repeated subjects and using only connectives for relations found in the source. It MUST NOT add an idea, an adjective or a lead-in to make a sentence longer.
- **FR-003**: The advice to split an idea into a fragment for rhythm MUST be removed.
- **FR-004**: B13 MUST NOT state a sentence length, a sentence count or a ratio as a condition or a target.
- **FR-005**: B13's **Không flag** MUST cover every exception in User Story 2 and the edge cases.
- **FR-006**: The paragraph check in `references/writing-workflow.md` MUST lead to B13 for choppy passages, and the rhythm note of the technical profile MUST say that explanatory prose is included.
- **FR-007**: No route may exceed its reading budget in `benchmarks/route-budget.json`, and the budgets MUST NOT be raised.
- **FR-008**: The change MUST NOT add a pattern, a script or a detection step, or edit `SKILL.md`. The count stays at 57.
- **FR-009**: Evidence and decision go to `calibration/LOG.md`, and the synthetic cases CS01–CS12 and CK01–CK08 to `calibration/test-cases.md`.
- **FR-010**: B4 MUST cover User Story 3 at the end of any paragraph or message, with its exceptions in **Không flag**.

## Success Criteria *(mandatory)*

- **SC-001**: On CS01–CS05, the edited text joins the marked sentences and keeps every listed fact.
- **SC-002**: On CS06–CS12, what must be kept is kept.
- **SC-003**: Every route is at or under its current budget.

SC-001 and SC-002 need a model run, which has not been made.

## Assumptions

- One native speaker's observation is enough to widen an existing pattern, as Fio decided for B18 in spec 041. All examples are synthetic, and the cases are development cases that show no rate.
- A text pasted for a small edit does not pass through the workflow file. It reaches B13 through the existing word "nhịp" in the lookup table of `SKILL.md`; whether that is enough is for the model run to show.
- Version, changelog and release are outside this spec.
