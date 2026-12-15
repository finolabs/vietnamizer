# Research: voice profiles on Google Drive

Checked on 12 and 14/12/2026. "Session" means the Claude Code desktop session that wrote this spec, with Google's Drive connector on.

| Question | Finding | Consequence |
|---|---|---|
| Can the connector replace a file's content? | Session: `update_file` changes metadata only. No tool writes new content into an existing file. | Updates replace the file: create, check, trash the old one |
| Can it read a JSON file as text? | Session: `read_file_content` lists `text/*`, Docs, Office, PDF and image types, and not `application/json`. **Step 0, 15/12/2026:** a `.json` file created as `text/plain` with conversion off reads as text. | `registry.json` is created with a plain-text type and no conversion |
| Is the text it returns exact? | **Step 0:** no. The reader turned `[` and `]` into `\[` and `\]` and changed the spaces at line ends. The download tool returned the exact bytes. | The registry uses objects and no arrays, so the text form stays readable. Before a copy, a replacement or a header check, the agent works from the exact content where the host can get it |
| Does a trashed file disappear from a search? | **Step 0:** no. A trashed file came back in a folder search with `trashed: true`. | Trashed files are ignored in every lookup |
| Does a folder lookup ignore letter case? | **Step 0:** yes. `Vietnamizer` at the top of My Drive found the folder `vietnamizer`. | One standard folder, whatever its case |
| Does it keep Markdown as it is? | Session, 11/12/2026: a Markdown file created with conversion off kept its type and its exact size, 15,602 bytes. PJ06 of spec 039 read one back. | Profiles stay Markdown |
| Can it change a file made elsewhere? | Anthropic's page says it may be unable to rename, share, move or trash a file it did not create. Session: each file reports whether it can be trashed. | Check that before creating a replacement |
| Can a lookup stay inside one folder? | Session: the search accepts a parent folder together with a name. | No search of the whole Drive, which is what went wrong in PJ06 |
| Is the standalone Claude Science app a target? | Its access ends on 16/12/2026, and on 08/01/2027 for Enterprise. | Out of scope |

Sources: [Google Drive connector](https://claude.com/docs/connectors/google/drive), [Claude Science in Claude](https://claude.com/docs/claude-science-in-claude/connectors-and-skills), [migration FAQ](https://claude.com/docs/claude-science/migration-faq), `specs/039-cloud-voice-profiles/runs.md`.

The tool names above describe one host on one day. The skill text describes abilities and never depends on these names.
