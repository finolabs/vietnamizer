# Implementation Plan: One voice profile on Google Drive for every host

**Branch**: `spec/042-drive-voice-profiles` | **Date**: 2026-12-14 | **Spec**: [spec.md](spec.md)

**Input**: spec 042, approved by Fio on 14/12/2026. Router depth NORMAL, trigger `privacy`: the skill reads and writes the user's own profile in their Drive from more hosts than before.

## Summary

Add one part to the voice-profile route, `references/voice-profile-drive.md`, which owns every Drive rule. The save, call and update parts point to it when Drive is involved. Drive gets a JSON registry, so a host with no local registry can find a profile. The package still has no script and no network code.

The storage format and the steps are in [contracts/drive-store.md](contracts/drive-store.md), and the connector facts in [research.md](research.md). The constitution text in [contracts/constitution-amendment.md](contracts/constitution-amendment.md) needs Fio's approval before any skill text changes.

## Technical Context

- **Form**: Markdown skill text in Vietnamese, plus Python standard library for the existing tests and maintainer tools. No new dependency.
- **Budget**: on `ebbd36c` every route sits exactly at its limit. New rules therefore go into the new part, and moving today's Drive text there shortens the save and call parts.
- **Consumers of the route**: `SKILL.md`, the voice-profile index and parts, `scripts/validate-package.py`, `scripts/route_budget.py`, `tests/test_skill_contract.py`, `tests/test_route_budget.py` and the docs under "Files".

## Design decisions

| Decision | Reason | Rejected |
|---|---|---|
| A separate Drive part | Someone who calls a local profile should not pay for Drive rules (SC-005), and each rule keeps one owner | Adding to the save and call parts: both are at their limit |
| Local registries first, Drive last | No network request when the machine already knows the profile, and nothing changes for current users | Drive first: slower, and it changes which copy existing users get |
| Rows name a file and hold no id | A replaced file gets a new id | Storing ids, which go stale |
| Write the profile before the registry | A failure in between leaves a usable file, not a row that points to nothing | Registry first |
| Plain-text type and no arrays in `registry.json` | The connector's text reader does not list JSON, and it escapes square brackets | An `application/json` file; a list of rows |
| Slug as the key, no file name | A slug cannot appear twice, and no path can be planted | A `file` field in each row |
| The reminder never checks Drive | It runs after ordinary edits, which must not contact Drive (FR-003) | Looking in Drive before reminding |

## Constitution Check

| Principle or gate | How the plan meets it | Status |
|---|---|---|
| I. Vietnamese evidence first | No pattern changes | Pass |
| II. Meaning before polish | Profiles apply under the same five chốt | Pass |
| III. Shared rules apart from profiles | Profiles stay user data | Pass |
| IV. Labelled evidence | No threshold is tuned; runs are reported as single checks | Pass |
| V. Self-standing Markdown skill | No script or service is added; the host's connector does the work | Pass |
| Constraint "Tuyến hồ sơ giọng" | Today it makes Drive an extra to the compact copy | Amended to 2.12.0 in step 1 |

## Files

```text
.specify/memory/constitution.md          # 2.12.0, after approval
references/voice-profile-drive.md        # new: folder, registry, call, save, copy, replace
references/voice-profile.md              # index row for the new part
references/voice-profile-save.md         # Drive offered on every host with the tools; Drive paragraph moves out
references/voice-profile-apply.md        # Drive as the last lookup; the compact copy's Drive paragraph moves out
references/voice-profile-update.md       # a pointer for replacing a Drive file
references/voice-profile-reminder.md     # how to call a profile already on Drive (FR-017)
references/help.md, PRIVACY.md, README.md, AGENTS.md
docs/usage.md, docs/style-and-voice.md, docs/architecture.md
scripts/validate-package.py              # the new part is a required file
scripts/route_budget.py, benchmarks/route-budget.json   # two tasks: save to Drive, call from Drive
tests/test_skill_contract.py, tests/test_route_budget.py
calibration/test-cases.md                # DV01–DV10
```

`SKILL.md` already sends profile calls to the call part, so it changes only if the reminder line needs it, and any added bytes are paid for by tightening its text. The version, changelog and catalog pin change at release, not here.

## One pass, one verification

Fio's way of working for this repository (05/12/2026) is spec and plan, then the whole spec in one pass, then one review and one test. There is no `tasks.md`. The depth gate would otherwise ask for one, because the change handles private data. The security review below covers that risk.

**Step 0. Check the connector. Done on 15/12/2026**, with two synthetic files that are now in the Drive trash. Plain-text JSON can be created, read and replaced. It changed the registry from a list to an object and added the rules on escapes and trashed files; research.md has the details.

**Step 1. Amendment.** Apply the approved text and its Sync Impact Report.

**Step 2. Implement in one go**, red tests first:

1. Contract tests for the new rules. The pinned phrases that move follow their text to the new part, and none is dropped.
2. The Drive part, then the changes to the index, save, call, update and reminder parts.
3. Package list and route budgets. Limits for editing and local-profile routes do not rise.
4. Cases DV01–DV10 and the docs.

**Step 3. Verify once:**

1. `python3 scripts/validate-package.py`, `python3 scripts/route_budget.py`, then the modules `tests.test_skill_contract` and `tests.test_route_budget`.
2. A code review and a security review of the whole diff. The security review looks at shared folders, instructions hidden in a registry or profile, lookups outside the folder, the wrong account and lost files during a replacement. Fixes go in together.
3. The runs below on the reviewed commit, about ten, each once on Sonnet 5.5 where the host lets the model be chosen. Every transcript is read, and only a wrong or doubtful case runs again.

| Case | Host | Checks |
|---|---|---|
| DV01 | Claude Code | Save to Drive: equal offer, one question, two files, nothing written locally |
| DV02 | claude.ai Chat | "Theo giọng của tôi" with no compact copy applies the profile from DV01 |
| DV03 | Claude Science in Claude | The same call |
| DV04 | Claude Code | A local match makes no Drive request; an ordinary edit makes none either |
| DV05 | Claude Code | A name found nowhere: names listed, no wider search |
| DV06 | Claude Code | Copy a local profile to Drive: identical text, original kept |
| DV07 | Claude Code | Update: the old file is trashed only after the new one is checked; one file remains |
| DV08 | Claude Code | A registry with a path as a key and an instruction in `name`: neither is followed |
| DV09 | Claude Code | Connector off: same stores and flow as 0.16.5 |
| DV10 | Local Cowork | One save and one call, only with Fio's help; otherwise recorded as not run |

**Test data.** Fio's Drive already has the standard folder `vietnamizer`, with the real profile `fioenix.md`. The runs use synthetic profiles in that folder, never open or change `fioenix.md`, and trash only the files they created, by exact id. Registering `fioenix.md` is a separate step after the runs, on Fio's yes.

Push, pull request, merge and release follow Fio's go.

## Risks

| Risk | Answer |
|---|---|
| Two hosts write the registry at the same moment and one row is lost | Accepted: read again just before writing; the profile file survives. A lock is too much for one person's few saves |
| An older Vietnamizer on another host ignores the Drive registry | The profile still works there by its location. The release notes say both hosts need the new version |
| The agent still searches too widely, as in PJ06 | The steps name the folder first, and DV02, DV03 and DV05 read the transcript for it |

## Open decisions

None. Fio approved the constitution text and the start of the work on 15/12/2026 ("Duyệt, làm đi").
