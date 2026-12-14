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
