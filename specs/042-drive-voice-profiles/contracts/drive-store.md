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

1. On Chat, a compact copy with the called name comes first. If it names a Drive file, the existing rules for that line apply.
2. Then the project registry, then the home registry, where the host has them.
3. No match so far, and the Drive tools are visible: find the folder at the top of My Drive, then `registry.json` inside it, by exact name.
4. Match by slug. For `cá nhân` or "theo giọng của tôi", the choice among personal rows follows `references/voice-profile-apply.md` section 5.
5. Look at the metadata of `<slug>.md` in that folder: one file that is not in the trash, not a shortcut, not editable by other people. Then read it and check its header.
6. Apply it. Name the profile and say it came from Drive.

Two folders or two files of the same name: ask, showing the modification times. No registry or no match: say so and stop. A failed connection is reported as a failure, not as "no profile".

## Saving or copying a profile

1. One question names the folder (and that it will be created, if so), `<slug>.md`, and the registry row.
2. After the yes, check the folder for sharing and for an existing `<slug>.md`. An existing file follows the overwrite rules of `references/voice-profile-save.md` section 4.
3. Create the profile file and check the name, folder and size returned.
4. Read the registry again, change only this row, and write it.
5. Report each file that was written. If step 4 fails, say that the profile is saved but can be called by its location only.

A backslash before punctuation or changed spaces in text the connector returns come from its reader. A copy or a replacement therefore starts from the exact content, through a download tool where the host has one; without one, the agent removes only those escapes and shows the result before writing.

A copy takes the stored text unchanged and leaves the original in place. If a local registry has the same slug, the agent says the local copy is used first on this machine and asks once whether to remove that row.

In a folder the user chose instead, step 4 is skipped and the agent says that other hosts need the location.

## Replacing a file

Applies to a profile update and to `registry.json`.

- **A tool that writes content into an existing file is visible**: use it.
- **Otherwise**, after a yes to a question that says the old file goes to the Drive trash:
  1. Check that the old file has not changed since it was read, and that it can be trashed. If either fails, write nothing and explain.
  2. Create the new file and check it.
  3. Trash the old file. If that fails, say that two files now exist and which one is new.

When the registry must be replaced while saving, the question in "Saving" says so too.

## Consent

| Action | Consent |
|---|---|
| Read the registry and the one matching profile | The user's call |
| Read a location the user names | One question naming it, as today |
| Create the folder, the profile and the row | One question naming all three |
| Trash an old version | Named in the question |
| Share, change permissions, convert, delete forever | Never |
