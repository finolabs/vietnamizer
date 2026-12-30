# Implementation Plan: Learn a personal voice from the user's own agent chat history

**Branch**: `claude/awesome-cray-1l5j13` | **Date**: 2026-12-30 | **Spec**: [spec.md](spec.md) | **Research**: [research.md](research.md)

## Summary

One script in the package reads and filters two fixed files; one new reference part, `references/voice-chat-history.md`, owns the flow. Everything after the filter reuses the learn and save parts of the voice-profile route.

## Design decisions

| Decision | Reason | Rejected |
|---|---|---|
| The script knows its paths and takes host names | A wrong or injected argument cannot open another file | A path argument |
| `--check` only tests that the files exist | The consent question must name real files and dates before anything is read | Asking about both files blindly |
| Below the floor the output has counts and no text | The agent cannot draft from a sample it never saw, even when asked to | Returning the text with a warning |
| Any secret sign drops the whole entry, and naming a password, API key or one-time code is already a sign | A mask can leave part of a secret behind, and people write the value next to these words in too many ways to match | Masking secrets; requiring a separator after the word |
| Masks prefer to hide too much | A hidden word costs little for voice; a leaked path or number cannot be taken back | Narrow masks |
| Repeated prompts count once, at most 150 newest entries are shown | One canned prompt must not reach the floor or fill the context | Counting repeats |
| A new reference part and a new task in the reading budget | Every existing route is at its limit; the part is read only for this source | Adding the flow to `voice-sources.md` |
| Antigravity CLI is not read | Its format is not confirmed | Guessing from the field name in the spec |

## Constitution Check

The two texts Fio approved on 2026-11-16 are applied as 2.13.0. Principle V holds: the skill does everything else without the script, and the script uses the standard library, no network, no environment variable and no file write; `tests/test_read_prompt_history.py` checks this from the source. Principle IV is open for the floor (O2).

## Verification

1. `tests/test_read_prompt_history.py`, the package and distribution tests, the validator, the reading budget and both packagers.
2. CH01–CH12 in `calibration/test-cases.md` where a host is available here, once per model.

## Still open

- **O2**: the floor of 30 entries and 1,500 words is not calibrated. It needs consented chat samples from Fio: one labelled development set and a separate holdout set, both outside the repository. On 2026-12-30 Fio waived the calibration-before-release condition for this release only; the numbers stay provisional and labelled uncalibrated, and the calibration stays open.
- A run on a real machine with a real history, by its owner.
