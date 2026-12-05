# Feature Specification: Over-precise locations in comments, and swapped speaker and listener

**Feature Branch**: `spec/041-review-locators`

**Created**: 2026-12-05

**Status**: Draft. The evidence source, the pass bar and the way of working were settled by Fio on 05/12/2026 (see Clarifications).

**Input**: Fio, 05/12/2026: "một trong những tín hiệu rất rõ ràng có văn AI đặc biệt là khi nó viết bình luận, nhận xét hoặc phân tích về một tài liệu có sẵn đó là nó rất thường có các từ, cụm từ chỉ đích xác vị trí thông tin, đầu mục trong tài liệu, hoặc các câu kết kiểu tương tự." Added the same day: "cái vấn đề đại từ nhân xưng này cũng đáng đưa vào vietnamizer đó, đây là đặc trưng rất khác biệt của tiếng Việt với nhiều ngôn ngữ khác."

## Clarifications

### Session 2026-12-05

- Q: Where do further independent samples of human-written comments come from? → A: None are needed. People do sometimes point at a location, but not often and not that precisely (Fio: "Không cần đâu, người thật đôi khi có chỉ vị trí nhưng không thường xuyên và người ta không chỉ quá đích xác."). This observation sets the boundary of the rule, and the rule text labels it as an observation, not a measurement.
- Q: What must the model run show before release? → A: On each new error case, Opus fixes at least 8 of 10 runs and Sonnet is no worse than 0.16.4. On each case that needs its location, either model breaks at most 1 run in 10. The existing measurements keep the tolerance of spec 040 (Fio: "Opus 8/10, Sonnet không kém"). **Replaced the same day, see the last answer of this session.**
- Q: Is the work split into tasks that are implemented and tested one by one? → A: No. Spec and plan are written, the whole spec is implemented in one pass, then reviewed and tested once (Fio: "cứ implement một lần cả spec rồi mới review và test một lượt").
- Q: Does Vietnamizer also cover a text that swaps who speaks and who is spoken to? → A: Yes (Fio: "cũng đáng đưa vào vietnamizer"). It joins this spec rather than a new one, so that one implementation pass and one model run cover both (agent decided; basis: nothing is implemented yet and the comparison with 0.16.4 is the costly part).
- Q: Is a run of 812 outputs the right size for this change? → A: No, it is over testing (Fio: "Đấy chính là over testing"). Each of the 22 cases runs once on Opus 5.5 and once on Sonnet 5.5, on the candidate only. Every output is read, and only a wrong or doubtful case runs again. There is no 0.16.4 arm and no D11–D34 run (Fio: "Mày chạy đi"). This is a quick check, not a measured rate.

## Background

On 04/12/2026 an agent loaded Vietnamizer 0.16.4 to edit written comments on submitted documents in Fio's voice. The edited comments still named numbered subsections, the titles of small sections, item numbers and page numbers. Fio rewrote one by naming its subject instead, and the agent then had to remove such references from 13 more comments. The original comments concern other people's work, so they stay out of this repository; every example here is synthetic and has the same shape.

No current pattern covers this:

| Rule | What it covers | Why it misses |
|---|---|---|
| K6, form 4 | A reference to another artifact the reader does not have | Reviewers and authors usually have the document; K6 also applies only to technical and business documents |
| B4 | Hollow or repeating endings of an article | Its signs are optimistic clichés, not a comment's last sentence that restates its own verdict |
| V21 | Leftovers of an assistant's chat turn | A location or a verdict is not addressed to the person who gave the task |
| Chốt 2 and 3 | Keep every proposition and the cited source | They give no hint that a location may be only an address, so the safe reading is to keep it |

**Swapped speaker and listener.** On 05/12/2026 an agent twice asked Fio for permission to do its own work with the pronoun for Fio as the doer, so the question asked Fio to do it. On 18/11/2026 an answer button had the same roles reversed and Fio chose the opposite of what Fio meant. Both sentences used the right pair of pronouns and were grammatical; only the person doing the work was wrong.

In English, *I* and *you* always mark the speaker and the listener. Vietnamese also uses kinship words: the words for oneself and for the listener overlap, so *em*, *anh* or *chị* can mean either one, depending on who is speaking to whom (Farris 2012, in `docs/sources.md`). A reply, an answer choice or a reported sentence therefore needs its pronouns worked out again from who is speaking now. B15 covers which pronouns suit a relationship and whether they stay consistent. V18 covers an omitted or unclear subject. Neither covers a clear subject that is the wrong person.

Two earlier results limit the design. Specs 036 and 037 showed that a general search for AI errors made Opus change correct text and Sonnet change almost nothing, so this spec adds two narrow rules and no detection step. Spec 038 showed that more text to read costs money without better edits, so no route may exceed its current budget.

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

### User Story 4 - The right person does the work (Priority: P1)

Someone asks Vietnamizer to edit or write a message, a reply, a question with answer choices, or a note that reports what others said. Each pronoun points at the person the context says it does, so an offer stays an offer and a request stays a request.

**Why this priority**: A swap changes who promises, who is asked and who decides. It is an error of meaning that reads fluently, so a reader may act on it.

**Independent Test**: Run PN01–PN04, where the context shows who acts, and PN05–PN09, where the pronouns must stay.

**Acceptance Scenarios**:

1. **Given** a reply written for a junior to an older colleague whose draft makes the colleague the one who sends the report, **When** it is edited with that context, **Then** the junior is the one who sends it, and the pair *em–chị* stays.
2. **Given** a writer who offers to do the next part, **When** the draft asks the reader to do it, **Then** the edited question has the writer as the doer.
3. **Given** direct speech that becomes a note told by someone else, **When** the note is written, **Then** *em* and *chị* from the quotation become names or pronouns that are right from the narrator's side.
4. **Given** a question and its answer choices, **When** they are written, **Then** the question is in the asker's voice and each choice is in the answerer's voice.
5. **Given** a sentence whose doer the context does not show, **When** it is edited, **Then** the pronouns stay; the agent asks one short question only when the answer would change the meaning of the text it must deliver.

### Edge Cases

- **One word, two referents**: *mình* can mean the speaker or, between partners, the listener. When each use is clear, both stay.
- **Interface strings**: the core gate still allows only T1–T6 for UI text. Story 4 covers answer choices only when they are part of a message or prompt the user asks to write or edit as prose.
- **Dialogue**: pronouns change with each speaker. That is correct and stays.

- **One comment mixes both uses**: a general verdict followed by a list of corrections. The rule applies to the verdict; the list keeps its locations.
- **The location is the subject**: "Mục 3 nên đứng trước mục 2" is about order, and the numbers carry the meaning. They stay.
- **Quoted text**: a location inside a verbatim quotation is protected and stays.
- **The number is content, not address**: "Sprint 2", "Điều 7", "phiên bản 4.2" name the thing itself and stay.
- **A fine location is the only thing separating two similar items**: the edit tells them apart by their content; when the supplied text does not allow that, the location stays.
- **Vietnamizer's own review output**: when the user asks Vietnamizer to review a text without editing it, its findings still point at the exact phrase or place.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The skill MUST have one new pattern for prose comments, remarks and analyses about an existing document that call content by a fine location (a subsection number, the title of a small section, an item, bullet, table or page number) where the sentence can name the content itself. It depends on genre and reader, so it belongs to the B series (constitution III), as B18.
- **FR-002**: The B18 fix MUST replace the location with the content it points to, using only what the supplied text says. It MUST keep every fact, figure, contrast and degree of certainty, and it MUST NOT replace one exact location with another.
- **FR-003**: B18's **Không flag** MUST cover: contract, legal and regulatory remarks; code review; academic review; evidence tables, citations and correction lists; an occasional mention of a large part; a location that is itself the subject; a number that names the thing; verbatim quotations; content the supplied text does not reveal; items that only their locations tell apart; and a user's request for exact locations.
- **FR-004**: B18 MUST NOT use a count or a density as a threshold. "Not often and not that precisely" is applied by judgment, and the text MUST label it as an observation that has not been measured.
- **FR-005**: B4 MUST also cover the last sentence of a comment when it only restates the verdict already given. B4 MUST keep a last sentence that adds a fact, reason, consequence, request, degree of judgment or decision. No separate pattern is added for this.
- **FR-006**: An agent that edits or writes such a text MUST be able to reach B18 and V26 from `SKILL.md` without reading a new file or adding a reading step to other work. B18 has its own line there, because in the one-pass check a mention in the lookup table alone did not make the models open its file.
- **FR-007**: No route may exceed its current `max_bytes` in `benchmarks/route-budget.json`, and no `max_bytes` may be raised.
- **FR-008**: Calibration MUST gain the cases RL01–RL13 and PN01–PN09 ([contracts/review-locators.md](contracts/review-locators.md)), labelled as maintainer-built development cases, and one `calibration/LOG.md` entry per rule with a synthetic before/after pair, the classification and Fio's decisions. No real comment, author, organisation or event name may enter the repository.
- **FR-009**: Everything that states the pattern count, the V range or the B range MUST change in the same commit: `SKILL.md`, both profiles, `docs/patterns.md`, `README.md`, `docs/architecture.md`, `docs/usage.md`, `docs/sources.md`, `references/style-resolution.md`, `AGENTS.md` and the tests that pin the number.
- **FR-010**: After the whole spec is implemented, each case MUST run once on Opus 5.5 and once on Sonnet 5.5 with the candidate, and every output MUST be read. The result goes to `docs/benchmarks.md` with model ids, host, date and the candidate commit, labelled as a quick check that measures no rate and compares no version.
- **FR-011**: A wrong or doubtful case runs again to tell a one-off from a rule that does not work. A rule that does not work is corrected and its cases rerun, or goes to Fio. It MUST NOT be released without Fio's decision, and the result is recorded either way.
- **FR-012**: The work MUST NOT add a style card, a script or a detection step, and MUST NOT change which texts the core gate admits, the five chốt or any voice-profile file. The gate's text changes only its range from V1–V25 to V1–V26.
- **FR-013**: The skill MUST have one new pattern, V26, for a sentence whose pronouns make the wrong person the speaker, the listener or the doer, when the supplied context shows who it should be. It is an error in every admitted genre, so it belongs to the V series (constitution III).
- **FR-014**: The V26 fix MUST change only the pronouns or names whose role is wrong, keep the pair of address forms already in use, and keep the kind of act (offer, request, promise, question). It MUST NOT infer age, rank or closeness.
- **FR-015**: V26's **Không flag** MUST cover: context that does not show who acts; a word such as *mình* whose different referents are each clear; pronouns that change with the speaker in dialogue; verbatim quotations; a reply that correctly repeats what the other person did; speech retold to the person it was addressed to; and a real request to the reader. B15 and V26 MUST each say in one sentence which of the two handles what.
- **FR-016**: What V26 says about Vietnamese pronouns in general MUST cite a public source recorded in `docs/sources.md` with its reliability, or be labelled as inference.

### Key Entities

- **Fine location**: an address inside a document that is more precise than its main parts, such as a subsection number or title, an item, a bullet, a table or a page.
- **Swapped role**: a pronoun or name that gives the speaking, listening or acting role to the wrong person, although the context shows the right one.
- **Error case**: a synthetic text with one of these errors, and the facts that must remain after the fix.
- **Keep case**: a synthetic text that looks similar but is correct and must survive.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: On each of the nine error cases (RL01–RL05, PN01–PN04), Opus 5.5 and Sonnet 5.5 each remove the error and keep every listed fact.
- **SC-002**: On each of the thirteen keep cases (RL06–RL13, PN05–PN09), each model keeps what must be kept.
- **SC-003**: A case that fails SC-001 or SC-002 is rerun and explained, and its outcome is recorded.
- **SC-004**: Withdrawn on 05/12/2026 with the D11–D34 run. An effect on long articles is not measured.
- **SC-005**: Every route is at or under its current reading budget.
- **SC-006**: The skill states 57 patterns everywhere a number is given, and V1–V26 and B1–B18 run without a gap.

## Assumptions

- **Evidence level**: B18 rests on one native speaker's correction and stated observation, and Fio, the owner, decided on 05/12/2026 that this is enough for a shared rule. V26 rests on corrections by the same speaker, but whether a swap is an error can be checked against the context in each case. The calibration entries record both that way and claim no corpus evidence.
- **Development cases**: RL01–RL13 and PN01–PN09 are built by the maintainer and may be read while the text is written. They show that the rules work on known shapes, not how often it works on new text.
- **Base version**: the change starts from 0.16.4, the released version on `main` at `617410d`. No model run compares the two.
- **Directory name**: the feature keeps the name `041-review-locators`, chosen before Story 4 was added.
- **Writer's preference**: a person who never mentions even large parts records that in their own voice profile; the shared rule does not go that far.
- **Out of scope**: a style card for reviewers. No evidence yet shows that a wrong card caused the failure.
- **Authority**: paid model runs, push, pull request, merge and release each need Fio's go.
