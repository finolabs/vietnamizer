# Feature Specification: Write it right the first time

**Feature Branch**: `claude/peaceful-fermi-3exu6n`

**Created**: 2027-01-02

**Status**: Draft on the branch. The owner approved the spec and the draft on 02/01/2027. SC-001 was met in one quick run per case. SC-002 failed once, on NW05 with Sonnet. See `docs/benchmarks.md`. The owner declined to grade User Story 4 and approved the release on the agent's own comparison with the notes.

**Input**: Vietnamizer was built to edit text that an agent has already written. The owner wants the agent to write well on the first attempt, and reports that agents write very short, clipped sentences where people link several ideas, use modifiers and sometimes repeat a word on purpose.

## Clarifications

### Session 2027-01-02

- Q: Must the user paste an instruction into `CLAUDE.md` or a similar file? → A: No. The skill's description decides when it is used (owner's question; see the trigger check below).
- Q: What separates writing that needs the skill from ordinary conversation? → A: Whose words the text is. Text the user will send, post, submit or sign uses the skill. The agent's own reply to the user does not.
- Q: May the skill drop points when it writes from notes? → A: No, as settled in spec 044. It keeps every point unless the user allows a selection.
- Q: Does the skill ask for a voice sample before writing? → A: No. The existing one-line reminder stays. The standalone prompt does ask, because it has no profile route.

## Background

Spec 037 stopped because a model does not notice the unnatural phrases it writes itself. Spec 044 showed that editing an existing batch breaks its template only in part, while rewriting from the source did better. Writing well first does not depend on noticing an error afterwards. It depends on what the agent has, and how it relates the points, before the first sentence.

Writing from notes does not fix this by itself: in RC03 both models turned three notes into three clipped sentences.

Two quick checks on 01/01 and 02/01/2027, with synthetic input, led to this design. They are development checks, not rates.

| Check | Result |
|---|---|
| Three briefs, Opus and Sonnet, with and without the section "Viết thành lời" | Sentences were better connected in all six pairs. Opus still added advice the notes did not contain |
| Ten first requests, current and new description | For five writing requests, Opus used the skill 5/5 with both. Sonnet used it 1/5 with the current description and 5/5 with the new one. Neither used it for five ordinary questions |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - The skill is there when the writing starts (Priority: P1)

**Independent Test**: TG01–TG14 in `calibration/test-cases.md`.

1. **Given** a request to write something the user will send, post, submit or sign, **When** Vietnamizer is not named, **Then** the agent loads it before writing.
2. **Given** a question, advice, a summary for the user to read, a status report or code, **When** the agent answers, **Then** it does not load the skill.

### User Story 2 - Notes become connected prose (Priority: P1)

**Independent Test**: NW01–NW06.

1. **Given** loose notes whose relations are stated, **When** the text is written, **Then** sentences carry those relations instead of one sentence per note.
2. **Given** notes with no stated relation, **When** the text is written, **Then** no cause is invented.
3. **Given** notes without advice, feeling or a next step, **When** the text is written, **Then** none is added.

### User Story 3 - Text that should be short or plain stays so (Priority: P1)

**Independent Test**: NW07–NW10.

### User Story 4 - The change is compared before release (Priority: P1)

Six synthetic briefs, each written three ways on one model: plainly, with this route and the owner's sample, and plainly then edited by 0.16.9. The plan was for the owner to grade the 18 texts blind. The owner declined, so the agent compared each text with its notes instead. That check is not blind and shows only which points were added or lost. The sample and the texts stay outside the repository.

## Requirements *(mandatory)*

- **FR-001**: The description MUST say when to use the skill by whose words the text is, and when not to. The plugin adapter MUST carry the same description.
- **FR-002**: Writing from ideas, notes, a brief or an outline MUST have its own route, `references/write-first.md`, separate from editing.
- **FR-003**: The route MUST settle reader, purpose and the relations between points before the first sentence, and ask only when a gap would change the content.
- **FR-004**: The route MUST NOT require long sentences, modifiers or repetition. It permits them when the material supports them. It MUST NOT set a length, count or ratio, or list banned words.
- **FR-005**: The route MUST keep the five checks of `SKILL.md`, including every point and quantity of the notes.
- **FR-006**: A card, sample or genre that calls for short or plain text MUST win over the route's default rhythm.
- **FR-007**: `docs/write-first-prompt.md` MUST hold a standalone prompt for agents that cannot install the skill. A test MUST keep its writing rules identical to the route's.
- **FR-008**: No existing route may exceed its budget and no budget may be raised. The new route gets its own.
- **FR-009**: The package MUST NOT gain a hook, a script or an instruction to edit the user's agent configuration. The pattern count stays 57.
- **FR-011**: With a voice sample, the route MUST check the text against it before returning and MUST NOT carry over its set phrases, openings or emoji unless the user wants them.
- **FR-010**: All examples MUST be synthetic.

## Success Criteria *(mandatory)*

- **SC-001**: TG01–TG14 behave as listed on Opus and Sonnet.
- **SC-002**: NW01–NW10 meet their expected result and keep every listed fact.
- **SC-003**: The comparison in User Story 4 is recorded with its limits.

## Assumptions

- Requests were tested at the start of a conversation in Claude Code. Codex, Antigravity and Chat may choose skills differently.
- That agents write short text because they were trained and told to be concise is an inference, not a finding.
- Version, changelog and release are outside this draft.
