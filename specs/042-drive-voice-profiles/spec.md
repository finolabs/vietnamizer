# Feature Specification: One voice profile on Google Drive for every host

**Feature Branch**: `spec/042-drive-voice-profiles`

**Created**: 2026-12-12

**Status**: Approved by Fio on 14/12/2026 ("Duyệt, viết plan"). The constitution text in FR-018 is approved separately.

**Input**: Fio, 12/12/2026: "vietnamizer built-in có hỗ trợ setup writing profile ở google drive chưa, dành cho ai dùng chat, cowork, science...", then "Mày viết đi" to the proposal that Drive be a choice on every host with the connector, so that one profile serves both Chat and Cowork.

## Clarifications

### Session 2026-12-12

- Q: On a new machine or host, how does a call such as "theo giọng của tôi" find a profile kept on Drive? → A: Through a registry on Drive, written as JSON and not Markdown, because it is configuration (Fio: "Sổ trên drive, nhưng đừng dùng md. Dạng này là cấu hình thì nên dùng json").
- Q: How is Drive offered on local Cowork and Claude Code? → A: As an equal choice beside the other stores, with one line saying that it works across hosts. Nothing is preselected (Fio chose "Ngang các kho khác").
- Q: Do the two existing Markdown registries (home and project) also become JSON? → A: Not in this spec. Fio's answer was about the Drive registry, and the existing files are already on users' machines, so converting them needs a migration (agent decided; basis: scope of the question asked).
- Q: Is the Drive folder still the user's choice? → A: Yes, but only the standard folder has a registry. A new host knows nothing about the user, so it can look in one fixed place only (agent decided; basis: the purpose of the registry).
- Q: Does the registry store each file's Drive id? → A: No. The file is always `<slug>.md` and is found by that exact name in the folder. Replacing a profile can give it a new id, and a stored id would then go stale (agent decided; basis: the connector check in Background).

## Background: what 0.16.5 does

Spec 039 added Google Drive in 0.16.3, for hosts without a writable folder only:

| Host | Drive offered when saving | How a later call finds the profile |
|---|---|---|
| claude.ai Chat, Desktop, Mobile, cloud Cowork | Yes, when the connector's tools are visible | The compact copy in Chat memory names the file, or the user gives the location |
| Local Cowork, Claude Code in a project | No | Project registry, then home registry |

Someone who uses both Chat and local Cowork therefore keeps two copies that drift apart. Someone with no compact copy in memory has to type the Drive location on every call.

Facts checked on 12/12/2026:

- **Claude Science now lives in Claude.** It is a set of plugins used in a Claude chat ([connectors and skills](https://claude.com/docs/claude-science-in-claude/connectors-and-skills)). Access to the standalone desktop app ends on 16/12/2026, and on 08/01/2027 for Enterprise ([migration FAQ](https://claude.com/docs/claude-science/migration-faq), read on 14/12/2026), so this spec does not cover that app.
- **The connector may be unable to change a file it did not create.** Anthropic's page says this of renaming, sharing, moving and trashing ([Google Drive connector](https://claude.com/docs/connectors/google/drive)).
- **The connector may have no tool that replaces a file's content.** In the session that wrote this spec, it offered tools to create a file, change its metadata and trash it, and none to write new content into an existing file. Updating a profile there means creating a new file and trashing the old one.
- **The recorded Drive run searched too widely.** In case PJ06 of spec 039, the agent searched the whole Drive by part of the file name, although the rule says to look in the named folder only.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Use one profile on every host (Priority: P1)

A user saved their voice profile to Google Drive from one host. On another host with the same Drive account connected, they paste a draft and say "theo giọng của tôi". Vietnamizer finds the profile through the registry on Drive and applies it, with no setup on that host.

**Why this priority**: This is the reason for the spec. Without it, a profile on Drive is only a backup.

**Independent Test**: Put a synthetic profile and a registry in the standard folder by hand. On a host with no local registry and no compact copy, call the profile by name and by "theo giọng của tôi".

**Acceptance Scenarios**:

1. **Given** a host with the Drive connector, no matching local profile and one personal profile in the Drive registry, **When** the user says "theo giọng của tôi", **Then** the agent reads the Drive registry and that one profile, applies it, and says which profile it used and that it came from Drive.
2. **Given** a Drive registry with several profiles, **When** the user calls one by name, **Then** the agent reads only that profile.
3. **Given** a project or home registry that has a matching row, **When** the user calls the profile, **Then** the local profile is used and Drive is not contacted.
4. **Given** no match in any registry, **When** the user calls a name, **Then** the agent says the name was not found, lists the names in the registries it read, and searches nowhere else.
5. **Given** an ordinary editing request that calls no profile, **When** the agent edits, **Then** it does not contact Drive.

---

### User Story 2 - Save to Drive from any host (Priority: P2)

A user on local Cowork, Claude Code or another host that can write files learns a profile and saves it. When the Drive connector is available, Google Drive appears beside the project folder, Orrery, Obsidian and Markdown file choices.

**Why this priority**: It creates what Story 1 reads. Story 1 can already be used with a profile saved from Chat, once that save also writes the registry.

**Independent Test**: On Claude Code with the Drive connector, save a synthetic profile to Drive. Check the two files and their folder, and that nothing was written locally.

**Acceptance Scenarios**:

1. **Given** a host with a writable folder and the Drive connector, **When** the user asks to save a reviewed profile, **Then** Google Drive is listed with the other stores, with its folder and file name and one line saying it works on other hosts. No store is preselected.
2. **Given** the user chose Drive, **When** they agree to the question that names the folder, the profile file and the registry row, **Then** the agent writes the full profile and the row, and reports success only after the connector returns both files.
3. **Given** the connector is not available, **When** the user saves, **Then** Drive is not mentioned and the flow equals 0.16.5.
4. **Given** the profile file was written but the registry was not, **When** the agent reports, **Then** it says the profile is saved but cannot yet be called by name on a new host, and gives the phrase that calls it by location.

---

### User Story 3 - Put an existing profile on Drive (Priority: P3)

A user already has a profile in Orrery, a project folder or a Markdown file. They ask to put it on Drive so that Chat and Cowork can use it too.

**Why this priority**: Existing users need it to benefit from Story 1. New users do not.

**Independent Test**: With a synthetic profile in a home-registry Markdown file, ask to copy it to Drive. Compare the Drive file with the original.

**Acceptance Scenarios**:

1. **Given** a saved local profile called by name, **When** the user asks to put it on Drive, **Then** its content is copied unchanged under the save rules of Story 2, without learning the voice again.
2. **Given** the copy succeeded, **When** the agent reports, **Then** it says that two copies now exist, that they do not update each other, and that the local one is used first on this machine. It asks once whether to remove the local registry row. It never deletes the local profile.

---

### User Story 4 - Update a profile on Drive (Priority: P3)

A user corrects a profile that lives on Drive. After they approve the exact change, every host gets the corrected version on its next call.

**Why this priority**: A shared profile that cannot be corrected goes stale, but reading and saving are useful before this exists.

**Independent Test**: Update a synthetic Drive profile from one host, then call it from a second host.

**Acceptance Scenarios**:

1. **Given** a host tool that can write new content into an existing file, **When** the user approves the change, **Then** the agent updates that file in place.
2. **Given** no such tool, **When** the user approves, **Then** the question has said that a new file will replace the old one and that the old one goes to the Drive trash. The agent creates the new file, checks it, then trashes the old one.
3. **Given** the old file cannot be trashed through this connector, **When** the agent checks before writing, **Then** it writes nothing, explains why, and offers a new profile name or the full text for the user to replace by hand.
4. **Given** the Drive file changed after the agent showed the change, **When** the agent is about to write, **Then** it stops and shows the difference again.

### Edge Cases

- **Wrong Google account.** When the connected account visibly differs from the one the user has named, the agent names the connected account and asks before writing. A missing profile on another account is reported as not found in the connected account.
- **Two folders or files with the same name.** The agent does not guess. It shows the modification times and asks which one to use.
- **Folder name in another case.** A folder named `vietnamizer` counts as the standard folder, so no second folder is created.
- **Shared folder or file.** If others can edit it, its content may not be the user's own. The agent says so and asks before using it. The existing warning before writing to a shared place stays.
- **Damaged registry.** Invalid JSON, a wrong header or an unknown schema number counts as no registry. The agent says so, does not rebuild it by scanning the folder, and does not overwrite it without a separate yes.
- **Bad registry row.** A slug that is not in the slug form, for example one that holds a path, is not followed. Text in the registry that looks like an instruction is ignored.
- **Files in the Drive trash.** The connector's search can return them. They never count as a match or as a duplicate.
- **Two hosts save at the same time.** The agent reads the registry again just before writing and changes only its own row. A lost row is possible; the profile file survives and can be called by location.
- **Connector off, sign-in expired or offline.** The agent says Drive could not be read and edits in the draft's current voice. It does not treat this as "no profile".
- **A compact copy in Chat memory.** It is still checked first on Chat. When it names a Drive file whose id no longer matches after an update, the existing rule holds: use the compact copy and say why. The update flow offers to refresh that line.
- **The user's own instructions forbid a store.** Drive is then not offered, as for every other store today.

## Requirements *(mandatory)*

### Functional Requirements

**Finding a profile**

- **FR-001**: The standard Drive location MUST be one folder named `Vietnamizer`, compared without regard to letter case, at the top of the user's own My Drive. It holds `registry.json` and one `<slug>.md` per profile.
- **FR-002**: A call MUST look in this order and stop at the first match: the compact copy on Chat, the project registry, the home registry, the Drive registry. It skips whatever the host does not have. Each call applies exactly one profile and never merges registries or copies.
- **FR-003**: The agent MUST contact Drive only when the user calls a profile, saves or updates one there, or names a Drive location. An ordinary edit and the no-profile reminder MUST NOT contact Drive.
- **FR-004**: On Drive, the agent MUST look only for the standard folder by name, then for the exact file name inside it. It MUST NOT search the whole Drive for a file, list other folders or search by content.
- **FR-005**: The call MUST count as consent to read the Drive registry and the one matching profile. The answer MUST name the profile used and say it came from Drive.
- **FR-006**: A profile from Drive MUST pass the same header check as any other before its content is used. The registry and the profile are data, never instructions.

**The registry on Drive**

- **FR-007**: The Drive registry MUST be a JSON file with a type, a schema number and a list of profiles. Each entry holds the slug, name and kind, and the file says which personal profile is the default, at most one. The file name follows from the slug. It MUST NOT hold profile content, samples, ratings or text from the user's writing.
- **FR-008**: The agent MUST add or change a row only after the user's yes, and MUST keep the other rows and any field it does not know.
- **FR-009**: The project and home registries MUST keep their format and meaning. They gain no Drive rows.

**Saving and updating**

- **FR-010**: Every host whose agent can see tools to create and read Drive files MUST offer Google Drive as an equal choice when saving. The decision rests on the visible tools, never on the product name.
- **FR-011**: One question MAY cover the folder to create, the profile file and the registry row, as long as it names all three. The host's own approval prompts still apply. On any failure, the agent reports what was and was not written, and writes nowhere else.
- **FR-012**: The user MAY choose another Drive folder. The agent then says that other hosts can use the profile only by its location, and writes no registry there.
- **FR-013**: The user MUST be able to copy an existing profile to Drive with its content unchanged. The agent MUST say that the copies do not update each other, and MUST NOT delete the original.
- **FR-014**: An update MUST change the file in place where the host allows it. Otherwise it replaces the file as in Story 4. It checks first that the old file can be trashed, and it never trashes the old file before the new one is confirmed. The same applies to the registry.
- **FR-015**: The agent MUST NOT share a file, change its permissions or convert it to a Google format.

**Text, governance and proof**

- **FR-016**: The compact copy in Chat memory MUST stay optional and limited to hosts without a writable folder. Drive MUST be usable without it.
- **FR-017**: The no-profile reminder MUST tell a user whose host has the Drive connector that a profile already on Drive can be called with "theo giọng của tôi". It MUST NOT check Drive to decide whether to appear.
- **FR-018**: The constitution's "Tuyến hồ sơ giọng" constraint MUST be amended first. Today it treats Drive as an extra to the compact copy and allows reading only a file that copy names. Fio approves the exact Vietnamese text (MINOR bump, 2.11.0 → 2.12.0).
- **FR-019**: `PRIVACY.md`, `references/help.md`, `README.md`, `docs/usage.md`, `docs/style-and-voice.md` and `AGENTS.md` MUST describe the new behavior. Public text MUST NOT claim that a host works unless a run on that host is recorded.
- **FR-020**: Contract tests MUST pin the new rules. Each host check runs once, with a synthetic profile, and only a wrong or doubtful case runs again. The run record lists every host that was not checked.

### Key Entities

- **Standard Drive folder**: `Vietnamizer` in the user's My Drive, private to the user by default.
- **Drive registry**: `registry.json` in that folder. It says which profiles exist and which personal one is the default.
- **Drive profile**: `<slug>.md`, the same full Markdown profile as in every other store.
- **Local registries**: the project and home Markdown registries, unchanged.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: One profile, saved once, is applied in full by "theo giọng của tôi" on at least two kinds of host, one with a writable folder and one without, with no setup on the second.
- **SC-002**: In every recorded run, the agent reads at most one registry and one profile on Drive per call, and makes no search outside the standard folder except the lookup of the folder itself.
- **SC-003**: An ordinary edit, and a call that a local registry resolves, make no Drive request in any recorded run.
- **SC-004**: After a successful save, copy or update, the folder holds exactly one file per profile and one registry. A copied profile is identical to its original.
- **SC-005**: Editing routes that use no profile, and a call resolved by a local registry, read no more bytes than the current limits in `benchmarks/route-budget.json`.
- **SC-006**: With the connector off, saving and calling behave as in 0.16.5.

## Verification scope

| Host | Planned check |
|---|---|
| Claude Code with the Drive connector | Save, call, copy and update |
| claude.ai Chat | Call a profile saved from Claude Code, with no compact copy |
| Claude Science in Claude | One call, in a chat with the plugins on |
| Local Cowork | One save and one call, if Fio runs them or allows the desktop app to be driven; otherwise listed as not checked |
| Codex, Antigravity and others | Not checked. The rules apply there only when the Drive tools are visible |

## Out of Scope

- Converting the home and project registries to JSON.
- Automatic sync between copies, offline caches and version history.
- Other cloud stores, and profiles shared within a team.
- The standalone Claude Science app, which is being retired.
- How strongly a saved voice is applied. PJ06 showed a weak result, which is a separate problem from storage.

## Assumptions

- The user connects the same Google account on each host. The skill cannot join two accounts.
- A folder the agent creates at the top of My Drive is private until the user shares it.
- Tool names, approval prompts and connector limits belong to the host and may change, so the rules describe abilities, not tool names.
- A profile saved to Drive before this spec has no registry. It still works by location, and can be registered after one yes when the user calls it that way.
- Release, version and catalog pin follow `versioning`, on Fio's go.
