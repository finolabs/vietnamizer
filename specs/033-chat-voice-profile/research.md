# Research: prompt-history formats (O4)

**Checked**: 2026-12-30. Only synthetic prompts were used; no person's history was opened.

| Host | How it was checked | Finding |
|---|---|---|
| Claude Code 2.1.358 | Ran the CLI in a pseudo-terminal with an empty temporary config folder, typed a command, a sentence and a bracketed paste of four lines, then read the file it wrote | `history.jsonl` holds one object per line: `display` (string), `pastedContents` (object), `timestamp` (integer, milliseconds), `project`, `sessionId`. The paste is in `pastedContents`; `display` holds `[Pasted text #1 +3 lines]`. Commands are stored as typed (`/help`) |
| Codex | Read `codex-rs/message-history/src/lib.rs` on the main branch of `openai/codex` | One object per line: `session_id` (string), `ts` (integer, seconds), `text` (string). Pastes are not marked. Saving can be turned off, and `max_bytes` drops the oldest lines |
| Antigravity CLI | Not available here, and no published format was found | Not confirmed, so the script has no path for it (FR-018) |

Consequences:

- A short paste is not marked by either host and cannot be told from typed text. The reference says so and leaves such entries out of evidence when authorship is unclear.
- Both hosts may hold fewer than 30 days, so the script reports the first and last day that hold entries.
- A last line without its newline is being written; it is skipped. Any other line that does not fit the format stops that host (FR-019).
