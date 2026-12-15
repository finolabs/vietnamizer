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
