# Contract: the Drive store

## Location

```text
My Drive/
  Vietnamizer/          # one folder, compared without regard to letter case
    registry.json
    <slug>.md           # full profile, unchanged format (spec 028 profile-format)
```

## `registry.json`

```json
{
  "type": "vietnamizer-profile-registry",
  "schema": 1,
  "default": "giong-cong-viec",
  "profiles": {
    "giong-cong-viec": {"name": "Giọng công việc", "kind": "personal"},
    "thuong-hieu-lua": {"name": "Thương hiệu Lúa", "kind": "brand"}
  }
}
```

- Each key of `profiles` is a slug as `references/voice-profile.md` section 1 defines it. Any other key is not followed. The profile file is always `<slug>.md` in the same folder, so the registry holds no path and no link.
- `kind` is `personal` or `brand`. `default` names one `personal` slug, or is absent. The first personal profile becomes the default without a question, as in the home registry.
- The file has no arrays, because a connector's text reader may escape square brackets (see research.md).
- No other field is written. An unknown field is kept as it is.
- The file is UTF-8, created with a plain-text type and no conversion to a Google format (checked in step 0, see research.md).
- Invalid JSON, another `type` or another `schema` means there is no usable registry. The agent says so, and neither rebuilds nor overwrites the file without a separate yes.

## Calling a profile

The call part sends two things to the Drive part: a lookup that no earlier place matched, and any location in Drive the user names, whether it opens the conversation or follows a miss. All call forms take the same path: a name, `cá nhân`, `personal` and "theo giọng của tôi" reach Drive before any answer that no profile exists. The outcome for "theo giọng của tôi" without a profile (section 1) comes only after Drive has missed or cannot be read.

1. On Chat, a compact copy with the called name comes first. If it names a Drive file, the existing rules for that line apply.
2. Then the project registry, then the home registry, where the host has them.
3. No match so far, and the Drive tools are visible: find the folder at the top of My Drive, then `registry.json` inside it, by exact name. Before reading the registry, look at the metadata and permissions of the folder and of that file: one file, not in the trash, not a shortcut. If someone else can edit the folder or the file, or the permissions cannot be seen, say so and ask before reading.
4. Match by slug. For `cá nhân` or "theo giọng của tôi", the choice among personal rows follows `references/voice-profile-apply.md` section 5.
5. Look at the metadata of `<slug>.md` in that folder: one file that is not in the trash, not a shortcut, with the same question if someone else can edit it. Then read it and check its header.
6. Apply it. Name the profile and say it came from Drive.

The Drive part owns the outcome of this lookup. Its answer is the only one the user gets: the call part adds no second message after it.

A compact copy's target and a location the user names go through the same checks before they are read. When the user declines, the compact copy is applied, or the edit keeps the draft's own voice. A location the user gives after a miss belongs to the same call and needs no new consent to read; a location given on its own needs one question that names it. On Chat with neither a matching compact copy nor the Drive read tools, "theo giọng của tôi" gets the outcome of section 1: the edit in the draft's own voice and one line saying there is no personal profile yet. Only a called name, `cá nhân` and `personal` included, gets the answer that no compact copy has that name and the request to paste the profile. The call part hands a Drive location over to the Drive part and does nothing more with it: no local path check and no local registry row. There the agent finds exactly the folder and file the user named, runs the checks above, checks the header and applies the profile; without a compact copy, a failure means editing in the draft's own voice. It may then offer to add a row, only for a file in the standard folder, and that writes the registry only.

Calling a profile and reading a compact copy's target need only a Drive read tool. Offering Drive as a store needs the create and read tools.

When the user names a Google account and another one is visibly connected, the agent says which one is connected and asks before it reads or writes anything in Drive.

Two folders or two files of the same name: ask, showing the modification times. No registry or no match for a name: say so, ask for a location and stop. For "theo giọng của tôi" the outcome is the one of section 1 instead, whether Drive missed or the host has no Drive tool: edit in the draft's own voice and say in one line that there is no personal profile. A missing profile never holds back the edit. A failed connection is reported as a failure, not as "no profile".

## Before any write

Every write uses this one preparation: saving, copying, updating, and adding a row for a file called by location. It runs before the user is asked, and the one question that follows covers all of it.

1. List the files that will be written: the profile, the registry, or both. No usable registry and the user wants none, or a folder other than the standard one: the registry is not on the list, and stays off it until the end.
2. For the folder and for each listed file that exists, look at who can see it, viewers included, not only editors. Read the content of `registry.json` only when the registry is on the list; an update of one profile, or a save without a row, reads no registry.
3. Choose the way each existing file is written: in place, or by replacement with the old one going to the trash.
4. Put into the one question: the files, the sharing or unknown access of each, and each old version that goes to the trash. When `<slug>.md` exists, the question offers another name. A name the user then gives is a new target: run this preparation for it and ask again before writing anything. For an update, this is the same question that confirms the diff.

Then write one file at a time, profile first, registry second, and finish these steps for one file before starting the next:

1. Look again at who can see the folder and the target file. If the audience is wider than the one the question named, or it was known then and cannot be seen now, write nothing and ask again, saying what changed or is now unknown.
2. Write the file.
3. Read it back by the id the connector returned and compare it with what was meant to be written. The yes to the write covers this one read, also in a folder or file others can edit or whose access cannot be seen: no second question. Every other read in such a place still asks first, a later read of the same file included.
4. Only after that comparison holds, move the old version to the trash, when there is one.

A replacement is a new file. It takes the folder's access, and access given to the old file alone does not carry over; the question says so when the old file had any.

## Saving or copying a profile

1. The folder comes first. Saving goes to the standard folder unless the user picks another one. In another folder, only that folder and the target file are looked at; the standard folder and its registry are not.
   Then look before asking: the metadata and sharing of the folder and of an existing `<slug>.md`, and, in the standard folder, the content of `registry.json` under the same checks as in a call. A registry that cannot be used is settled here: replace it with a new one, or save the profile without a row.
2. Ask the one question of "Before any write". It covers everything that will happen: the folder (and that it will be created), `<slug>.md`, the registry row, any sharing found (the yes then also covers writing to that shared place), any file that is overwritten, and any old version that goes to the trash. The save part asks no separate question about the folder or the row for a Drive save.
3. Create the profile file, or replace the existing one as "Replacing a file" says, and check it.
4. Skip this step when the registry is not on the list, and give the call by location. Otherwise read the registry again just before writing, change only this row, and write it. When the user agreed to replace a registry that cannot be used, check that it is still the same unusable file, then write a registry holding only this row, in the way the approved question named: in place over that file, or by "Replacing a file", and only then does the old file go to the trash. If it changed so that the approved question no longer covers the write, ask again.
5. Report each file that was written. If step 4 fails, say that the profile is saved but can be called by its location only.

A backslash before punctuation or changed spaces in text the connector returns come from its reader. What is written therefore has a known source:

- **Copy**: the exact original, from its store or a download tool. If only changed text is available, ask the user for the original and write nothing until then.
- **Profile update**: the full text the user approved.
- **Registry**: written again from the parsed data, with unknown fields and other rows kept.

A copy takes the stored text unchanged and leaves the original in place. If a local registry has the same slug, the agent says the local copy is used first on this machine and asks once whether to remove that row.

In a folder the user chose instead, the question names no registry, step 4 is skipped and the agent says that other hosts need the location.

## Replacing a file

Applies to a profile update and to `registry.json`.

- **A tool that writes content into an existing file is visible**: use it.
- **Otherwise**, after a yes to a question that says the old file goes to the Drive trash:
  1. Check that the old file has not changed since it was read, and that it can be trashed. If either fails, write nothing and explain.
  2. Create the new file. Using the id the connector returned, check its name and folder, then read it by that id and compare the whole content with what was meant to be written. Two files of one name are expected at this moment, so the rule on duplicate names does not apply. The comparison uses the exact content from a download tool. With only a text reader, the text must match once the reader's backslashes are removed, and the size in bytes must match too; a registry must parse to the same data. A host that can do neither cannot replace the file. When a usable registry is updated, every other row and field must still be there; an approved reset of an unusable one is compared with the one-row registry that was meant to be written. If the check fails, keep the old file where it is and say which file is which.
  3. Trash the old file, by the id checked in step 1. If that fails, say that two files now exist and which one is new.

When the registry must be replaced while saving, the question in "Saving" says so too.

## Consent

| Action | Consent |
|---|---|
| Read the registry and the one matching profile | The user's call |
| Read a location the user names | One question naming it, as today |
| Create the folder, the profile and the row | One question naming all three |
| Trash an old version | Named in the question |
| Share, change permissions, convert, delete forever | Never |
