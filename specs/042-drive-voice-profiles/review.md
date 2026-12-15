# Review record: spec 042

## Round 1, 15/12/2026

Codex (`gpt-6.2-sol`, medium) reviewed `0be98ef..ec18ca1` for code and security, read-only. Both verdicts: changes requested. Nothing was posted, because there is no pull request yet.

| # | Severity | Finding | Disposition |
|---|---|---|---|
| S1 | HIGH | The registry is read before its location and edit permissions are checked | Fix now |
| S2 | MEDIUM | A compact copy's target skips the shared-content check | Fix now |
| S3 | MEDIUM | A named account that differs from the connected one gates writes, not reads | Fix now |
| S4 | MEDIUM | "Check the new file" before trashing the old one is undefined | Fix now |
| S5 | MEDIUM | PRIVACY omits kept unknown fields and reads at a named location | Fix now |
| C1 | MEDIUM | A save can ask twice, or need the trash consent after writing | Fix now |
| C2 | MEDIUM | A miss or outage has two possible messages; the location phrase has no Drive steps | Fix now |
| C3 | MEDIUM | A copy can save reconstructed text | Fix now |
| C4 | MEDIUM | A host with only a read tool can no longer follow a compact copy's target | Fix now |
| C5 | MEDIUM | Public text claims other hosts work before any run is recorded | Fix now |
| C6 | LOW | Route names are matched as substrings in the budget test | Fix now, two lines |

## Round 2, 15/12/2026

Codex re-reviewed `ec18ca1..08a5530`. Closed: S1, S2, S3, C3, C4, C6. Both verdicts: changes requested, nothing above MEDIUM.

| # | Severity | Finding | Disposition |
|---|---|---|---|
| C1 | MEDIUM | The registry's content is first read after the profile is written | Fix now |
| C2 | MEDIUM | A Drive location given after a miss still reaches the local path checks | Fix now |
| C5 | MEDIUM | README and the style guide still promise more than was run | Fix now |
| S4 | MEDIUM | The check before trashing conflicts with the duplicate-name rule and can miss lost spaces | Fix now |
| S5 | MEDIUM | PRIVACY says the registry never holds paths, while unknown fields are kept | Fix now |
| S6 | MEDIUM | Saving to another folder still inspects the standard folder | Fix now |
| C7 | LOW | The baselines of the two new routes sit below their limits | Fix now, two numbers |

The coordinator checked each round 2 fix against the contract: all seven are closed. The next independent review is the one on the pull request.

## Round 3: pull request 109

Codex reviewed the whole change at `2ef9eca` and posted both comments on the pull request. Both verdicts: rework, nothing above MEDIUM.

| # | Comment id | Severity | Finding | Disposition |
|---|---|---|---|---|
| C8 | Code B1 | MEDIUM | "theo giọng của tôi" can end before the Drive lookup | Fix now |
| C9 | Code B2 | MEDIUM | A Drive location that opens a conversation is not handed to the Drive part | Fix now |
| C10 | Code B3 | MEDIUM | An update can ask about the trash after the diff was approved | Fix now |
| C11 | Code B4 | MEDIUM | A profile-only save can come back to the registry | Fix now |
| S7 | Security B1 | MEDIUM | The registry's own sharing, viewers included, is not named before a row is written | Fix now |
| S8 | Security B2 | MEDIUM | An update does not name the sharing of the file in the diff confirmation | Fix now |
| C12 | Code, deferrable | LOW | DV01 says metadata only, while an existing registry is read before the question | Fix now, one line |
| S9 | Security, deferrable | LOW | PRIVACY does not say what happens to a file's own access when it is replaced | Fix now, one sentence |

C10, C11, S7 and S8 share one cause: each flow described its own checks and question. The contract now has one preparation, "Before any write", that every flow uses.

All eight are fixed in `9ae983e`, checked by the coordinator against the contract; the next review round rules on them. A rerun of DV01 showed one more gap of the same kind, fixed after it: choosing another name did not say that the registry would be replaced.

## Round 4: pull request 109, review round 2

Codex reviewed `2ef9eca..0dd0401` and the whole change at `0dd0401`. It closed code B1 to B4 and security B1 and B2 of the round before, and both deferrable findings. Both verdicts: rework, nothing above MEDIUM. The round 1 comments had named the model as `gpt-6`, not the dispatch's `gpt-6.2-sol`, so the review gate does not count them; the round 2 comments name the full model.

| # | Comment id | Severity | Finding | Disposition |
|---|---|---|---|---|
| C13 | Code B1 | MEDIUM | The other-name choice can write to a target no question checked, and names a registry change where no registry is written | Fix now: a name the user gives is a new target with its own preparation and question |
| S10 | Security B1 | MEDIUM | Updating one profile reads the registry, beyond the request | Fix now: the registry content is read only when the registry is written |
| S11 | Security B2 | MEDIUM | A profile write can follow an audience that changed after the question | Fix now: look again at who can see the folder and the target just before each write |
| C14 | Code, deferrable | LOW | runs.md credits a call by name as half of SC-001, which asks for "theo giọng của tôi" | Fix now, one line |
| S12 | Security, deferrable | LOW | AGENTS.md lists the registry fields as its only content, while unknown fields are kept | Fix now, one sentence |

C13 comes from the coordinator's own sentence added after the DV01 rerun; the contract no longer promises that another name needs no second question.

## Round 5: pull request 109, review round 3

Codex reviewed `13da800` and approved both kinds (code comment 7723550760, security comment 7723560958). It left four deferrable findings, and the coordinator's trial of saving under another name added one. The owner chose to fix all five before the merge (15/12/2026).

| # | Source | Severity | Finding | Disposition |
|---|---|---|---|---|
| C15 | Code, deferrable | MEDIUM | "theo giọng của tôi" with no personal profile has two outcomes: edit and report, or ask for a location and stop | Fix now: the outcome of section 1 holds on every path |
| C16 | Code, deferrable | MEDIUM | Replacing an unusable registry, once approved, has no write step | Fix now |
| S13 | Security, deferrable | MEDIUM | An audience that was known and can no longer be read does not stop the write | Fix now: ask again |
| S14 | Security, deferrable | LOW | docs/style-and-voice.md says the registry holds only four fields | Fix now, one sentence |
| T1 | Coordinator's trial | MEDIUM | The trial trashed the old registry before reading the new one back, and checked the audience once for two writes | Fix now: the steps of each write stand in one ordered list |

## Round 6: after the merge

Codex approved `74d23c2` on both kinds (code comment 7724388807, security comment 7724394138) with four deferrable findings. PR 109 merged. The privacy sentence was corrected in release 0.16.6 (PR 110). The owner then asked for the other three (15/12/2026).

| # | Source | Severity | Finding | Disposition |
|---|---|---|---|---|
| C17 | Code, deferrable | MEDIUM | On Chat with neither a compact copy nor Drive, "theo giọng của tôi" asks for a pasted profile instead of editing | Fix: section 1 decides; only a called name gets the paste request |
| C18 | Code, deferrable | MEDIUM | An approved reset of an unusable registry always goes through the trash, even where the question named an in-place write | Fix: the write follows the way the question named |
| C19 | Code, deferrable | MEDIUM | Reading back a file just written to a shared folder can need a second question | Fix: the yes to the write covers that one read, by the returned id |

## Round 7: first review of pull request 112

Codex reviewed `18b9ae8` and asked for rework on both kinds (code comment 7727604466, security comment 7727610081). All findings are accepted.

| # | Source | Severity | Finding | Disposition |
|---|---|---|---|---|
| C20 | Code B1 | MEDIUM | An approved registry reset by a new file still has to keep every other row, so its own read-back fails | Fix: that check applies when a usable registry is updated; a reset is compared with the intended one-row registry |
| C21 | Code B2, security B2 | MEDIUM | PRIVACY.md promises a question before every read of a file others can edit | Fix: name the one exception |
| C22 | Code B3 | LOW | The shorter lookup text no longer says to choose a compact copy by name | Fix: restore the words |
| S15 | Security B1 | MEDIUM | The exception for the file just written can be read as covering a later read of that file | Fix: tie it to the read-back step of that write |
