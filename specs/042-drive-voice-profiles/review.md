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
