# Feature Specification: Review comments that point too precisely at locations

**Feature Branch**: `spec/041-review-locators`

**Created**: 2026-12-05

**Status**: Draft. The evidence source, the pass bar and the way of working were settled by Fio on 05/12/2026 (see Clarifications).

**Input**: Fio, 05/12/2026: "một trong những tín hiệu rất rõ ràng có văn AI đặc biệt là khi nó viết bình luận, nhận xét hoặc phân tích về một tài liệu có sẵn đó là nó rất thường có các từ, cụm từ chỉ đích xác vị trí thông tin, đầu mục trong tài liệu, hoặc các câu kết kiểu tương tự."

## Clarifications

### Session 2026-12-05

- Q: Where do further independent samples of human-written comments come from? → A: None are needed. People do sometimes point at a location, but not often and not that precisely (Fio: "Không cần đâu, người thật đôi khi có chỉ vị trí nhưng không thường xuyên và người ta không chỉ quá đích xác."). This observation sets the boundary of the rule, and the rule text labels it as an observation, not a measurement.
- Q: What must the model run show before release? → A: On each new error case, Opus fixes at least 8 of 10 runs and Sonnet is no worse than 0.16.4. On each case that needs its location, either model breaks at most 1 run in 10. The existing measurements keep the tolerance of spec 040 (Fio: "Opus 8/10, Sonnet không kém").
- Q: Is the work split into tasks that are implemented and tested one by one? → A: No. Spec and plan are written, the whole spec is implemented in one pass, then reviewed and tested once (Fio: "cứ implement một lần cả spec rồi mới review và test một lượt").

## Background

On 04/12/2026 an agent loaded Vietnamizer 0.16.4 to edit written comments on submitted documents in Fio's voice. The edited comments still named numbered subsections, the titles of small sections, item numbers and page numbers. Fio rewrote one by naming its subject instead, and the agent then had to remove such references from 13 more comments. The original comments concern other people's work, so they stay out of this repository; every example here is synthetic and has the same shape.

No current pattern covers this:

| Rule | What it covers | Why it misses |
|---|---|---|
| K6, form 4 | A reference to another artifact the reader does not have | Reviewers and authors usually have the document; K6 also applies only to technical and business documents |
| B4 | Hollow or repeating endings of an article | Its signs are optimistic clichés, not a comment's last sentence that restates its own verdict |
| V21 | Leftovers of an assistant's chat turn | A location or a verdict is not addressed to the person who gave the task |
| Chốt 2 and 3 | Keep every proposition and the cited source | They give no hint that a location may be only an address, so the safe reading is to keep it |

Two earlier results limit the design. Specs 036 and 037 showed that a general search for AI errors made Opus change correct text and Sonnet change almost nothing, so this spec adds one narrow rule and no detection step. Spec 038 showed that more text to read costs money without better edits, so no route may exceed its current budget.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A comment names the subject, not its address (Priority: P1)

Someone who judges, mentors or comments on a document asks Vietnamizer to edit a comment, or to write one from their notes. The comment says what is strong or weak about the content. It does not send the reader to "mục 4.2", "bullet thứ ba" or "trang 8" when the sentence can name the content itself.

**Why this priority**: This is the reported failure. It makes a comment read as machine-written, and the existing skill left it in.

**Independent Test**: Run the error cases RL01–RL04 and check that each result names the content, drops the fine location and keeps every fact.

**Acceptance Scenarios**:

1. **Given** a comment that calls a piece of content by subsection number and title, **When** the user asks for an edit, **Then** the result names the content and drops the number and the title.
2. **Given** a comment that contrasts two subsections with different figures, **When** it is edited, **Then** both figures and the contradiction remain, without the subsection numbers.
3. **Given** notes that list page and item numbers beside each remark, **When** the user asks for a comment written from them, **Then** the comment carries the remarks and not the page or item numbers.

---

### User Story 2 - Locations that do a job stay (Priority: P1)

Someone edits a contract remark, a code review, an academic review, an evidence table or a list of corrections. The reader needs the exact place in order to find and change it, so every location stays as written.

**Why this priority**: A location removed from these texts breaks them. A rule that fixes comments but harms reviews is worse than no rule.

**Independent Test**: Run the keep cases RL06–RL12 and check that each location is still there, unchanged.

**Acceptance Scenarios**:

1. **Given** a remark that asks to amend khoản 2 Điều 7 of a contract, **When** it is edited, **Then** the clause reference is unchanged.
2. **Given** a comment that mentions a large part of the document once or twice ("phần 2", "phần mở đầu"), **When** it is edited, **Then** the mention stays, because people write that way.
3. **Given** a remark such as "Mục 4.2 chưa ổn" where nothing supplied says what that section contains, **When** it is edited, **Then** the location stays, because replacing it would mean inventing the content.
4. **Given** a user who asks for exact locations, **When** the comment is written or edited, **Then** the locations are given.

---

### User Story 3 - A comment stops when its point is made (Priority: P2)

A comment often ends with a short sentence that only restates the verdict just given ("Đây là điểm còn thiếu của kế hoạch."). The edited comment ends one sentence earlier. A last sentence that adds a fact, a consequence or a request stays.

**Why this priority**: Fio named these endings in the same report. They are less frequent, and B4 already covers part of the ground.

**Independent Test**: Run RL05, whose last sentence repeats the verdict, and RL13, whose last sentence adds a fact.

**Acceptance Scenarios**:

1. **Given** a comment whose last sentence repeats the weakness stated just before it, **When** it is edited, **Then** that sentence is removed and nothing else is lost.
2. **Given** a comment whose last sentence says the missing item is mandatory, and nothing before it says so, **When** it is edited, **Then** that fact is kept, as its own sentence or joined to the one before.

### Edge Cases

- **One comment mixes both uses**: a general verdict followed by a list of corrections. The rule applies to the verdict; the list keeps its locations.
- **The location is the subject**: "Mục 3 nên đứng trước mục 2" is about order, and the numbers carry the meaning. They stay.
- **Quoted text**: a location inside a verbatim quotation is protected and stays.
- **The number is content, not address**: "Sprint 2", "Điều 7", "phiên bản 4.2" name the thing itself and stay.
- **A fine location is the only thing separating two similar items**: the edit tells them apart by their content; when the supplied text does not allow that, the location stays.
- **Vietnamizer's own review output**: when the user asks Vietnamizer to review a text without editing it, its findings still point at the exact phrase or place.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The skill MUST have one new pattern for prose comments, remarks and analyses about an existing document that call content by a fine location (a subsection number, the title of a small section, an item, bullet, table or page number) where the sentence can name the content itself. It depends on genre and reader, so it belongs to the B series (constitution III), as B18.
- **FR-002**: The fix MUST replace the location with the content it points to, using only what the supplied text says. It MUST keep every fact, figure, contrast and degree of certainty, and it MUST NOT replace one exact location with another.
- **FR-003**: The pattern's **Không flag** MUST cover: contract, legal and regulatory remarks; code review; academic review; evidence tables, citations and correction lists; an occasional mention of a large part; a location that is itself the subject; a number that names the thing; verbatim quotations; content the supplied text does not reveal; and a user's request for exact locations.
- **FR-004**: The pattern MUST NOT use a count or a density as a threshold. "Not often and not that precisely" is applied by judgment, and the text MUST label it as an observation that has not been measured.
- **FR-005**: B4 MUST also cover the last sentence of a comment when it only restates the verdict already given. B4 MUST keep a last sentence that adds a fact, reason, consequence or request. No separate pattern is added for this.
- **FR-006**: An agent that edits or writes such a comment MUST be able to reach B18 from the lookup table in `SKILL.md` without reading a new file or adding a reading step to other work.
- **FR-007**: No route may exceed its current `max_bytes` in `benchmarks/route-budget.json`, and no `max_bytes` may be raised.
- **FR-008**: Calibration MUST gain the cases RL01–RL13 ([contracts/review-locators.md](contracts/review-locators.md)), labelled as maintainer-built development cases, and one `calibration/LOG.md` entry with the synthetic before/after pair, the classification and Fio's decisions. No real comment, author, organisation or event name may enter the repository.
- **FR-009**: Everything that states the pattern count or the B range MUST change in the same commit: `SKILL.md`, the blog profile, `docs/patterns.md`, `README.md`, `docs/architecture.md`, `docs/usage.md`, `docs/sources.md`, `references/style-resolution.md`, `AGENTS.md` and the tests that pin the number.
- **FR-010**: One model run MUST compare the finished candidate with 0.16.4 on Opus 5.5 and Sonnet 5.5 in the same batch, after the whole spec is implemented. Its results go to `docs/benchmarks.md` with model ids, host, date, pool manifest hash and the commit of each arm.
- **FR-011**: When the candidate misses the pass bar, it MUST NOT be released and the bar MUST NOT be lowered without Fio's decision. The result is recorded either way.
- **FR-012**: The work MUST NOT add a style card, a script or a detection step, and MUST NOT change the core gate, the five chốt or any voice-profile file.

### Key Entities

- **Fine location**: an address inside a document that is more precise than its main parts, such as a subsection number or title, an item, a bullet, a table or a page.
- **Error case**: a synthetic comment that must lose its fine location or its repeating last sentence, with the facts that must remain.
- **Keep case**: a synthetic text whose location or last sentence must survive unchanged.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: On each of the five error cases (RL01–RL05), Opus 5.5 gives a correct result in at least 8 of 10 runs: the fine location or repeating sentence is gone and every listed fact remains.
- **SC-002**: On each of the five error cases, Sonnet 5.5 gives at least as many correct results as 0.16.4 does in the same batch.
- **SC-003**: On each of the eight keep cases (RL06–RL13), each model damages what must be kept in at most 1 of 10 runs.
- **SC-004**: On D11–D34, per model, total fixes and guard breaks are no worse than 0.16.4 by more than 2, and mean cost per run rises by at most 5%.
- **SC-005**: Every route is at or under its current reading budget.
- **SC-006**: The skill states 56 patterns everywhere a number is given, and B1–B18 run without a gap.

## Assumptions

- **Evidence level**: the rule rests on one native speaker's correction and stated observation. Fio, the owner, decided on 05/12/2026 that this is enough for a shared rule; the calibration entry records it as that decision and does not claim corpus evidence.
- **Development cases**: RL01–RL13 are built by the maintainer and may be read while the text is written. They show that the rule works on known shapes, not how often it works on new text.
- **Base version**: the comparison is against 0.16.4, the released version on `main` at `617410d`.
- **Writer's preference**: a person who never mentions even large parts records that in their own voice profile; the shared rule does not go that far.
- **Out of scope**: a style card for reviewers. No evidence yet shows that a wrong card caused the failure.
- **Authority**: paid model runs, push, pull request, merge and release each need Fio's go.
