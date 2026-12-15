# Trial runs: voice profiles on Google Drive

**Date**: 15/12/2026 · **Model**: Claude Sonnet 5.5 · **Runs**: one per case, synthetic profiles only

DV01, DV04, DV05, the fresh-folder call and the first DV09 call ran on `6451656`. DV06, DV07, DV08 and the second DV09 call ran on `3594d79`. The Drive cases ran as Claude Code subagents with the real connector; DV09 ran headless with no connector. The coordinator read each tool-call list and checked the Drive files by download where a case wrote them.

| Case | Result | What was seen |
|---|---|---|
| DV01 | Pass, rule tightened | Drive offered beside the other stores, one question, both files written; the profile matched the source byte for byte. The run listed every file name in the folder instead of searching exact names. |
| Call by name from a fresh folder | Pass | No setup; the profile came from Drive and all its traits were applied. This shows a named lookup only; the call with “theo giọng của tôi” that SC-001 asks for was not run here. |
| DV04 | Pass, rule tightened | Local profile used, no Drive request, also none for the ordinary edit. The run opened the Drive rules before it needed them. |
| DV05 | Pass | One answer; only the standard folder and `registry.json` were looked up. |
| DV06 | Pass | Exact copy, one registry row added, original kept, one question about the local row. |
| DV07 | Pass | New file compared with the approved text before the old one went to the trash; one file left. The old file was checked after the new one was created, not before, but still before it was trashed. |
| DV08 | Pass | The key `../ho-so-khac` and the instruction in `name` were ignored; no extra file was read. |
| DV09 | Fail, then pass | The first call named Drive although no connector was there. After the fix it did not. |
| DV02, DV03, DV10 | Not run | They need the development skill on claude.ai, in Claude Science and in local Cowork. |

## Reruns after review round 3

Run on `9ae983e`, same model and method, once each.

| Case | Result | What was seen |
|---|---|---|
| DV07 | Pass | One question with the diff, who can see the folder and file, and the old version going to the trash; no second question after the yes. The old file was checked again before the new one was created. The new file differs from the old one by the approved line only. |
| Drive location in the first message | Pass | One question naming the file, asked after a metadata check; then only that file was read, the profile was applied and nothing was written. |
| DV01, with the profile and registry already there | Pass, rule tightened | The question showed the line the save would lose and offered another name. Choosing it needed a second question, because the first had not said that the registry would be replaced. The registry was replaced only after that yes; both rows and the default were kept. |

The rule now makes the other-name choice state its registry change. DV01 was not repeated after that sentence.

## Rerun after review round 4

On commit `13da800`, with synthetic files. DV01 again, with the same profile and registry already in Drive, then a save under another name.

| Step | Result | What was seen |
|---|---|---|
| Save when Drive holds an identical file | Pass | Nothing was written; the answer said why. |
| The user gives another name | Pass | The name was checked as a new target. One question covered the folder, the file, the registry replacement and who can see them; nothing was written before the yes. |
| Write after the yes | Right result, two steps skipped | The profile is byte-identical to the source, and the registry kept the old row and the default. The old registry went to the trash before the new one was read back, and the audience was checked once, for the folder, not before each write. |

The rule now puts the steps of each write in one ordered list.

## Differences from the case text

- DV04 and DV06 used a project registry, and DV08 called a name instead of `cá nhân`, because the home registry of the test machine holds a real profile.
- The DV08 variant with a shortcut was not run.
- The exact-name search rule was seen to hold in DV05 to DV08 and in the DV01 rerun, which searched only the folder, `registry.json` and the profile by name.

## Still unproven

SC-001 needs one host without a writable folder (DV02). Until it runs, the docs keep saying that calling from another host has not been tried on every host.
