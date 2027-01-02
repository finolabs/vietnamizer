#!/usr/bin/env python3
"""Kiểm tra tính toàn vẹn của gói vietnamizer, không phụ thuộc thư viện ngoài."""

from __future__ import annotations

import json
import os
import re
import stat
import sys
import zipfile
from pathlib import Path, PurePosixPath

from distribution_assets import ASSETS, validate_svg
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parent.parent

# Ngân sách dòng cho từng loại file. references/ không giới hạn vì là bảng tra cứu.
LINE_BUDGETS = {
    "SKILL.md": 550,
    "profiles/personal-blog/rules.md": 320,
    "profiles/enterprise-technical/rules.md": 220,
}

# Tiền tố pattern và file sở hữu. Mỗi tiền tố phải đánh số liên tục từ 1.
PATTERN_OWNERS = {
    "V": ("references/missing-words.md", "references/sentence-structure.md", "references/terms-and-lead-ins.md"),
    "T": ("references/typography.md",),
    "B": ("profiles/personal-blog/rules.md",),
    "K": ("profiles/enterprise-technical/rules.md",),
}
PATTERN_FIELDS = ["Dấu hiệu", "Vì sao", "Sửa", "Không flag"]

# Thứ tự trong mỗi họ là thứ tự card trong khối danh sách ở SKILL.md và trong registry.
STYLE_FAMILIES = {
    "personal-blog": [
        "personal-narrative",
        "work-coordination",
        "public-expertise",
        "persuasive-marketing",
        "customer-reply",
        "review-comment",
    ],
    "enterprise-technical": [
        "technical-guide",
        "business-operations",
        "academic-analysis",
        "internal-announcement",
        "product-requirements",
        "news-report",
    ],
}
STYLE_CARDS = [card_id for cards in STYLE_FAMILIES.values() for card_id in cards]
STYLE_CARD_LIST_LEAD = "Mục đích/người đọc đã rõ → card, đọc `profiles/<họ>/styles/<card>.md`:"
STYLE_CARD_LIST_MAX_BYTES = 764
STYLE_REGISTRY = "references/style-resolution.md"
STYLE_CARD_FIELDS = [
    "Dùng khi",
    "Thanh ngữ vực",
    "Xưng hô",
    "Nhịp",
    "Thuật ngữ",
    "Cách kết",
    "Không tự thêm",
    "Ca kiểm thử",
]
STYLE_PROFILE_CARDS = {
    f"profiles/{family}/rules.md": {
        card_id: f"profiles/{family}/styles/{card_id}.md" for card_id in cards
    }
    for family, cards in STYLE_FAMILIES.items()
}
EXPECTED_PROFILE_FILES = {
    PurePosixPath(profile_path).relative_to("profiles").as_posix()
    for profile_path in STYLE_PROFILE_CARDS
} | {
    PurePosixPath(card_path).relative_to("profiles").as_posix()
    for cards in STYLE_PROFILE_CARDS.values()
    for card_path in cards.values()
}
EXPECTED_PROFILE_DIRECTORIES = {
    PurePosixPath(relative).parent.as_posix()
    for relative in EXPECTED_PROFILE_FILES
} | {
    PurePosixPath(relative).parent.parent.as_posix()
    for relative in EXPECTED_PROFILE_FILES
    if PurePosixPath(relative).parent.name == "styles"
}
PACKAGE_PAYLOAD = {"LICENSE", "SKILL.md", "profiles", "references", "agents", "assets"}
# Script duy nhất đi cùng gói (spec 033, Principle V). Mọi script khác trong repo là công cụ của maintainer.
PACKAGED_SCRIPTS = {"scripts/read-prompt-history.py"}
# Ngoài PACKAGED_SCRIPTS, payload đã stage không được chứa mã ở bất kỳ đâu, kể cả trong thư mục bị bỏ qua như __pycache__.
STAGED_FORBIDDEN_SUFFIXES = (".py", ".sh", ".js", ".mjs", ".ts")
# Nguồn của maintainer: được kiểm inventory và quét bí mật trong repo nhưng không vào gói phát hành.
SOURCE_ONLY_DIRECTORIES = {"calibration"}
REFERENCE_FILES = {
    "references/missing-words.md", "references/sentence-structure.md",
    "references/terms-and-lead-ins.md", "references/typography.md",
    "references/writing-workflow.md", "references/write-first.md", "references/style-sources.md",
    "references/function-words.md",
    "references/style-resolution.md",
    "references/voice-from-samples.md",
    "references/voice-profile.md",
    "references/voice-profile-learn.md",
    "references/voice-profile-save.md",
    "references/voice-profile-apply.md",
    "references/voice-profile-update.md",
    "references/voice-profile-reminder.md",
    "references/voice-profile-drive.md",
    "references/voice-analysis.md",
    "references/sino-vietnamese.md",
    "references/terminology-consistency.md",
    "references/voice-sources.md",
    "references/voice-chat-history.md",
    "references/brand-voice.md",
    "references/help.md",
}
CALIBRATION_FILES = {
    "calibration/LOG.md",
    "calibration/test-cases.md",
    "calibration/register-notes.md",
}
EXACT_DIRECTORY_FILES = {
    "references": REFERENCE_FILES,
    "calibration": CALIBRATION_FILES,
    "agents": {"agents/openai.yaml"},
    "assets": {f"assets/{name}" for name in ASSETS},
}
FORBIDDEN_PAYLOAD_PATTERNS = (
    (
        "credential",
        re.compile(rb"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    ),
    (
        "credential",
        re.compile(rb"\bsk-[A-Za-z0-9_-]{20,}\b"),
    ),
    (
        "credential",
        re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    ),
    (
        "machine path",
        re.compile(rb"/(?:Users|home)/[^/\s]+/"),
    ),
    (
        "machine path",
        re.compile(rb"\b[A-Za-z]:\\Users\\[^\\\s]+\\", re.IGNORECASE),
    ),
)
# package-skill.sh chỉ chép đúng các payload root và PACKAGED_SCRIPTS; chép thêm scripts/ hay file khác sẽ không khớp.
PACKAGE_COPY_SOURCES = PACKAGE_PAYLOAD | PACKAGED_SCRIPTS

errors: list[str] = []


def fail(message: str) -> None:
    errors.append(message)


def ignored_generated_entry(path: Path) -> bool:
    return path.name == ".DS_Store" or "__pycache__" in path.parts or path.suffix == ".pyc"


def validate_payload_tree(root: Path, source_checkout: bool = False) -> None:
    """Chỉ cho phép thư mục và file thường nằm bên trong payload root.

    source_checkout=True là repo nguồn: thư mục SOURCE_ONLY_DIRECTORIES cũng được kiểm.
    Ở payload đã stage, các thư mục đó MUST NOT xuất hiện.
    """
    checked_names = set(PACKAGE_PAYLOAD) | (set(SOURCE_ONLY_DIRECTORIES) if source_checkout else set())
    if not source_checkout:
        for current, directories, files in os.walk(root, followlinks=False):
            base = Path(current)
            for name in sorted(directories):
                if (name == "scripts" and base != root) or base == root / "scripts":
                    fail(f"Payload phát hành không được chứa script: {(base / name).relative_to(root).as_posix()}/")
            for name in sorted(files):
                relative = (base / name).relative_to(root).as_posix()
                if relative in PACKAGED_SCRIPTS:
                    continue
                if name == "scripts" or base == root / "scripts" or name.endswith(STAGED_FORBIDDEN_SUFFIXES):
                    fail(f"Payload phát hành không được chứa script: {(base / name).relative_to(root).as_posix()}")
        for name in sorted(SOURCE_ONLY_DIRECTORIES):
            if (root / name).exists() or (root / name).is_symlink():
                fail(f"Payload phát hành không được chứa thư mục nguồn: {name}")

    try:
        resolved_root = root.resolve(strict=True)
    except OSError as error:
        fail(f"Không đọc được payload root {root}: {error}")
        return

    def validate_entry(path: Path, expected_kind: str | None = None) -> None:
        relative = path.relative_to(root)
        try:
            mode = path.lstat().st_mode
        except OSError as error:
            fail(f"Không đọc được entry đóng gói {relative}: {error}")
            return

        if stat.S_ISLNK(mode):
            fail(f"Payload không được chứa liên kết tượng trưng: {relative}")
            return
        if expected_kind == "file" and not stat.S_ISREG(mode):
            fail(f"Payload root phải là file thường: {relative}")
            return
        if expected_kind == "directory" and not stat.S_ISDIR(mode):
            fail(f"Payload root phải là thư mục: {relative}")
            return
        if not stat.S_ISDIR(mode) and not stat.S_ISREG(mode):
            fail(f"Payload chỉ được chứa thư mục và file thường: {relative}")
            return

        try:
            path.resolve(strict=True).relative_to(resolved_root)
        except (OSError, ValueError):
            fail(f"Entry đóng gói nằm ngoài payload root: {relative}")
            return

        if stat.S_ISDIR(mode):
            try:
                children = sorted(path.iterdir(), key=lambda child: child.name)
            except OSError as error:
                fail(f"Không đọc được thư mục đóng gói {relative}: {error}")
                return
            for child in children:
                validate_entry(child)

    checked_names |= PACKAGED_SCRIPTS
    if (root / "scripts").is_symlink():
        fail("Payload không được chứa liên kết tượng trưng: scripts")
    for relative in sorted(checked_names):
        path = root / relative
        if not path.exists() and not path.is_symlink():
            fail(f"Thiếu payload bắt buộc: {relative}")
            continue
        expected_kind = "file" if relative in {"LICENSE", "SKILL.md"} | PACKAGED_SCRIPTS else "directory"
        validate_entry(path, expected_kind)

    for directory_name, expected_files in EXACT_DIRECTORY_FILES.items():
        if directory_name not in checked_names:
            continue
        directory_root = root / directory_name
        if not directory_root.is_dir() or directory_root.is_symlink():
            continue
        entries = [
            entry
            for entry in directory_root.rglob("*")
            if not ignored_generated_entry(entry)
        ]
        actual_files = {
            entry.relative_to(root).as_posix()
            for entry in entries
            if entry.is_file() and not entry.is_symlink()
        }
        actual_directories = {
            entry.relative_to(root).as_posix()
            for entry in entries
            if entry.is_dir() and not entry.is_symlink()
        }
        missing_files = sorted(expected_files - actual_files)
        extra_files = sorted(actual_files - expected_files)
        if missing_files:
            fail(f"{directory_name} thiếu file canonical: {missing_files}")
        if extra_files:
            fail(f"{directory_name} chứa file ngoài inventory canonical: {extra_files}")
        if actual_directories:
            fail(
                f"{directory_name} chứa thư mục ngoài inventory canonical: "
                f"{sorted(actual_directories)}"
            )


    for name, square in ASSETS.items():
        try:
            validate_svg(root / "assets" / name, square=square)
        except (OSError, ValueError, ET.ParseError):
            fail(f"Asset SVG không hợp lệ hoặc chứa nội dung active/external: assets/{name}")

    profiles_root = root / "profiles"
    if not profiles_root.is_dir() or profiles_root.is_symlink():
        return
    profile_entries = [
        entry
        for entry in profiles_root.rglob("*")
        if entry.name != ".DS_Store"
    ]
    actual_files = {
        entry.relative_to(profiles_root).as_posix()
        for entry in profile_entries
        if not entry.is_dir()
    }
    actual_directories = {
        entry.relative_to(profiles_root).as_posix()
        for entry in profile_entries
        if entry.is_dir()
    }
    missing_files = sorted(EXPECTED_PROFILE_FILES - actual_files)
    extra_files = sorted(actual_files - EXPECTED_PROFILE_FILES)
    missing_directories = sorted(EXPECTED_PROFILE_DIRECTORIES - actual_directories)
    extra_directories = sorted(actual_directories - EXPECTED_PROFILE_DIRECTORIES)
    if missing_files:
        fail(f"Profiles thiếu file canonical: {missing_files}")
    if extra_files:
        fail(f"Profiles chứa file ngoài inventory canonical: {extra_files}")
    if missing_directories:
        fail(f"Profiles thiếu thư mục canonical: {missing_directories}")
    if extra_directories:
        fail(f"Profiles chứa thư mục ngoài inventory canonical: {extra_directories}")

    for relative in sorted(checked_names):
        path = root / relative
        entries = [path]
        if path.is_dir() and not path.is_symlink():
            entries.extend(sorted(path.rglob("*")))
        for entry in entries:
            if (
                ignored_generated_entry(entry)
                or entry.is_symlink()
                or not entry.is_file()
            ):
                continue
            try:
                content = entry.read_bytes()
            except OSError as error:
                fail(f"Không đọc được nội dung payload {entry.relative_to(root)}: {error}")
                continue
            for label, pattern in FORBIDDEN_PAYLOAD_PATTERNS:
                if pattern.search(content):
                    fail(
                        f"Payload chứa {label} trong "
                        f"{entry.relative_to(root).as_posix()}"
                    )


def payload_inventory(root: Path, archive_root: str | None = "vietnamizer") -> dict[str, Path | None]:
    inventory: dict[str, Path | None] = {}
    if archive_root:
        inventory[f"{archive_root}/"] = None
    for relative in sorted(PACKAGE_PAYLOAD | {"scripts"}):
        path = root / relative
        entries = [path]
        if path.is_dir():
            entries.extend(sorted(path.rglob("*")))
        for entry in entries:
            if ignored_generated_entry(entry):
                continue
            archive_name = entry.relative_to(root).as_posix()
            if archive_root:
                archive_name = f"{archive_root}/{archive_name}"
            if entry.is_dir():
                archive_name += "/"
            inventory[archive_name] = entry
    return inventory


def validate_archive(
    archive_path: Path,
    payload_root: Path,
    archive_root: str | None = "vietnamizer",
) -> None:
    validate_payload_tree(payload_root)
    if errors:
        return

    expected = payload_inventory(payload_root, archive_root)
    try:
        with zipfile.ZipFile(archive_path) as archive:
            entries = archive.infolist()
            names = [entry.filename for entry in entries]
            if len(names) != len(set(names)):
                fail("Archive chứa entry trùng tên")

            actual_names = set(names)
            expected_names = set(expected)
            missing = sorted(expected_names - actual_names)
            extra = sorted(actual_names - expected_names)
            if missing:
                fail(f"Archive thiếu entry: {missing}")
            if extra:
                fail(f"Archive chứa entry ngoài public payload: {extra}")

            for entry in entries:
                archive_name = PurePosixPath(entry.filename)
                if archive_name.is_absolute() or ".." in archive_name.parts:
                    fail(f"Archive chứa đường dẫn không an toàn: {entry.filename}")
                    continue

                mode = (entry.external_attr >> 16) & 0xFFFF
                file_type = stat.S_IFMT(mode)
                allowed_type = stat.S_IFDIR if entry.is_dir() else stat.S_IFREG
                if file_type not in (0, allowed_type):
                    fail(f"Archive chứa entry không phải file hoặc thư mục thường: {entry.filename}")
                    continue

                source = expected.get(entry.filename)
                if source is None or entry.is_dir():
                    continue
                try:
                    archived_bytes = archive.read(entry)
                    source_bytes = source.read_bytes()
                except (OSError, RuntimeError, zipfile.BadZipFile) as error:
                    fail(f"Không đọc được entry archive {entry.filename}: {error}")
                    continue
                if archived_bytes != source_bytes:
                    fail(f"Nội dung archive lệch staged payload: {entry.filename}")
    except (OSError, zipfile.BadZipFile) as error:
        fail(f"Không đọc được archive {archive_path}: {error}")


def exit_on_errors() -> None:
    if not errors:
        return
    for message in errors:
        print(f"LỖI: {message}", file=sys.stderr)
    raise SystemExit(1)


def read(relative: str) -> str:
    path = ROOT / relative
    if not path.exists():
        fail(f"Thiếu file bắt buộc: {relative}")
        return ""
    return path.read_text(encoding="utf-8")


def pattern_numbers(text: str, prefix: str) -> list[int]:
    return [int(n) for n in re.findall(rf"(?m)^### {prefix}(\d+)\.", text)]


def pattern_block(text: str, pattern_id: str) -> str:
    match = re.search(
        rf"(?ms)^### {re.escape(pattern_id)}\..*?(?=^### [VTBK]\d+\.|\Z)",
        text,
    )
    return match.group(0) if match else ""


if sys.argv[1:]:
    arguments = sys.argv[1:]
    if len(arguments) == 2 and arguments[0] == "--payload-root":
        payload_root = Path(arguments[1])
        validate_payload_tree(payload_root)
        exit_on_errors()
        print(f"Payload đóng gói hợp lệ: {payload_root}")
        raise SystemExit(0)
    if (
        len(arguments) in (4, 5)
        and arguments[0] == "--archive"
        and arguments[2] == "--payload-root"
        and (len(arguments) == 4 or arguments[4] == "--root-layout")
    ):
        archive_path = Path(arguments[1])
        payload_root = Path(arguments[3])
        archive_root = None if len(arguments) == 5 else "vietnamizer"
        validate_archive(archive_path, payload_root, archive_root)
        exit_on_errors()
        print(f"Archive đóng gói hợp lệ: {archive_path}")
        raise SystemExit(0)
    else:
        print(
            "Dùng: validate-package.py [--payload-root <thư-mục> | "
            "--archive <file> --payload-root <thư-mục> [--root-layout]]",
            file=sys.stderr,
        )
        raise SystemExit(2)

validate_payload_tree(ROOT, source_checkout=True)
exit_on_errors()

skill = read("SKILL.md")
readme = read("README.md")
guide_names = (
    "installation", "usage", "style-and-voice", "architecture", "patterns",
    "benchmarks", "sources", "changelog",
)
guides = {name: read(f"docs/{name}.md") for name in guide_names}
for name in guide_names:
    if f"](docs/{name}.md)" not in readme:
        fail(f"README.md chưa trỏ tới docs/{name}.md")

plugin_path = ROOT / ".claude-plugin" / "plugin.json"
plugin = json.loads(plugin_path.read_text(encoding="utf-8")) if plugin_path.exists() else {}
if not plugin:
    fail("Thiếu .claude-plugin/plugin.json")

antigravity_path = ROOT / ".antigravity-plugin" / "plugin.json"
antigravity = json.loads(antigravity_path.read_text(encoding="utf-8")) if antigravity_path.exists() else {}
if not antigravity:
    fail("Thiếu .antigravity-plugin/plugin.json")

# --- Frontmatter ---------------------------------------------------------

skill_version = ""
frontmatter_match = re.match(r"\A---\n(.*?)\n---\n", skill, re.DOTALL)
if not frontmatter_match:
    fail("SKILL.md phải mở đầu bằng YAML frontmatter")
else:
    frontmatter = frontmatter_match.group(1)

    # Một số nền tảng Agent Skills không hỗ trợ các khoá này ở cấp cao nhất.
    for key in ("compatibility:", "allowed-tools:", "version:"):
        if re.search(rf"(?m)^{re.escape(key)}", frontmatter):
            fail(f"Khoá frontmatter không portable ở cấp cao nhất: {key[:-1]}")

    version_match = re.search(r'(?m)^\s+version:\s*["\']([^"\']+)["\']\s*$', frontmatter)
    if not version_match:
        fail("SKILL.md thiếu metadata.version")
    else:
        skill_version = version_match.group(1)

# --- Đồng bộ version -----------------------------------------------------

readme_version_match = re.search(r"(?m)^- \*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*", readme)
if not readme_version_match:
    fail("README.md thiếu mục Lịch sử phiên bản")
changelog_version_match = re.search(
    r"(?m)^- \*\*([0-9]+\.[0-9]+\.[0-9]+)\*\*", guides["changelog"]
)
if not changelog_version_match:
    fail("docs/changelog.md thiếu lịch sử phiên bản")

versions = {
    "SKILL.md": skill_version,
    "README.md": readme_version_match.group(1) if readme_version_match else "",
    "docs/changelog.md": changelog_version_match.group(1) if changelog_version_match else "",
    "claude plugin.json": str(plugin.get("version", "")),
    "antigravity plugin.json": str(antigravity.get("version", "")),
}
if len(set(versions.values())) != 1:
    fail(f"Version lệch nhau: {versions}")

# --- Đánh số pattern liên tục -------------------------------------------

declared: set[str] = set()
for prefix, owners in PATTERN_OWNERS.items():
    owner = ", ".join(owners)
    text = "\n".join(read(path) for path in owners)
    numbers = sorted(pattern_numbers(text, prefix))
    if not numbers:
        fail(f"Không tìm thấy pattern nào có tiền tố {prefix} trong {owner}")
        continue
    if numbers != list(range(1, len(numbers) + 1)):
        fail(f"Pattern {prefix} trong {owner} phải đánh số liên tục từ 1, đang là {numbers}")
    for number in numbers:
        pattern_id = f"{prefix}{number}"
        declared.add(pattern_id)
        block = pattern_block(text, pattern_id)
        missing_fields = [field for field in PATTERN_FIELDS if f"**{field}:**" not in block]
        if missing_fields:
            fail(f"Pattern {pattern_id} trong {owner} thiếu mục: {missing_fields}")

# --- Danh mục chi tiết phải liệt kê đủ pattern ---------------------------

documented = set(re.findall(r"(?m)^\| ([VTBK]\d+) \|", guides["patterns"]))
missing = declared - documented
extra = documented - declared
if missing:
    fail(f"docs/patterns.md thiếu pattern trong bảng: {sorted(missing)}")
if extra:
    fail(f"docs/patterns.md liệt kê pattern không tồn tại: {sorted(extra)}")

# --- Registry phong cách -------------------------------------------------

blog_profile = read("profiles/personal-blog/rules.md")
technical_profile = read("profiles/enterprise-technical/rules.md")
style_registry = read(STYLE_REGISTRY)
registry_rows = re.findall(
    r"(?m)^\| `([a-z0-9]+(?:-[a-z0-9]+)*)` \| `([a-z0-9]+(?:-[a-z0-9]+)*)` \| `(profiles/.+/styles/.+\.md)` \|$",
    style_registry,
)
expected_registry_rows = [
    (card_id, PurePosixPath(profile_path).parent.name, card_path)
    for profile_path, cards in STYLE_PROFILE_CARDS.items()
    for card_id, card_path in cards.items()
]
if registry_rows != expected_registry_rows:
    fail(
        "Style registry phải khớp exact card/profile/path canonical: "
        f"mong đợi {expected_registry_rows}, đang là {registry_rows}"
    )
for card_id, _profile_id, card_path in expected_registry_rows:
    card = read(card_path)
    if not re.search(rf"(?m)^# `{re.escape(card_id)}`: ", card):
        fail(f"Style card `{card_id}` thiếu heading canonical trong {card_path}")
    missing_fields = [field for field in STYLE_CARD_FIELDS if f"- **{field}:**" not in card]
    if missing_fields:
        fail(f"Style card `{card_id}` thiếu field: {missing_fields}")
if f"`{STYLE_REGISTRY}`" not in skill:
    fail(f"SKILL.md chưa trỏ tới `{STYLE_REGISTRY}`")
card_section = skill.split("## Chọn card khi làm bài\n", 1)
card_block = card_section[1].strip().split("\n\n", 1)[0] if len(card_section) == 2 else ""
card_lines = card_block.splitlines()
if not card_lines or card_lines[0] != STYLE_CARD_LIST_LEAD:
    fail("SKILL.md: khối card phải mở bằng dòng mẫu đường dẫn `profiles/<họ>/styles/<card>.md`")
elif len(card_lines) != 1 + len(STYLE_FAMILIES):
    fail(f"SKILL.md: khối card phải có đúng {len(STYLE_FAMILIES)} mục, mỗi họ một mục")
else:
    for line, (family, cards) in zip(card_lines[1:], STYLE_FAMILIES.items()):
        prefix = f"- `{family}`: "
        if not line.startswith(prefix) or not line.endswith("."):
            fail(f"SKILL.md: mục card của họ `{family}` phải mở bằng `{prefix}` và kết bằng dấu chấm")
            continue
        pairs = [re.fullmatch(r"([^`;\s](?:[^`;]*[^`;\s])?) `([a-z0-9]+(?:-[a-z0-9]+)+)`", pair)
                 for pair in line[len(prefix):-1].split("; ")]
        if not all(pairs):
            fail(f"SKILL.md: mục card của họ `{family}` phải gồm các cặp `mục đích `card`` ngăn bằng `; `")
            continue
        listed = [pair.group(2) for pair in pairs]
        if listed != cards:
            fail(f"SKILL.md: họ `{family}` phải liệt kê đúng card theo thứ tự {cards}, đang là {listed}")
if len(card_block.encode("utf-8")) > STYLE_CARD_LIST_MAX_BYTES:
    fail(f"SKILL.md: khối card dài hơn {STYLE_CARD_LIST_MAX_BYTES} byte")
if re.search(r"profiles/[a-z0-9-]+/styles/[a-z0-9-]+\.md", skill):
    fail("SKILL.md không ghi đường dẫn card đầy đủ; dùng mẫu đường dẫn trong khối card")
if f"`{STYLE_REGISTRY}`" not in guides["style-and-voice"]:
    fail(f"docs/style-and-voice.md chưa trỏ tới `{STYLE_REGISTRY}`")
for card_id in STYLE_CARDS:
    if f"`{card_id}`" not in guides["style-and-voice"]:
        fail(f"docs/style-and-voice.md thiếu style card `{card_id}`")

k_count = len(pattern_numbers(technical_profile, "K"))
technical_registry_rows = [
    line
    for line in style_registry.splitlines()
    if line.startswith("| `enterprise-technical` |")
]
if len(technical_registry_rows) != 1:
    fail("Style registry phải có đúng một dòng cho base profile enterprise-technical")
elif f"Pattern K1–K{k_count}" not in technical_registry_rows[0]:
    fail(
        "Style registry phải đồng bộ dải pattern kỹ thuật: "
        f"mong đợi Pattern K1–K{k_count}"
    )

# --- Pattern cross-reference -------------------------------------------

if "V23" not in pattern_block(blog_profile, "B5"):
    fail("B5 phải phân vai với V23")
if "K7" not in pattern_block(blog_profile, "B8"):
    fail("B8 phải phân vai với K7")
if "B8" not in pattern_block(technical_profile, "K7"):
    fail("K7 phải phân vai với B8")
for profile_path in STYLE_PROFILE_CARDS:
    profile = read(profile_path)
    if f"`{STYLE_REGISTRY}`" not in profile:
        fail(f"{profile_path} chưa trỏ tới `{STYLE_REGISTRY}`")

# --- Package payload ----------------------------------------------------

package_script = read("scripts/package-skill.sh")
copied_payload: set[str] = set()
for line in package_script.splitlines():
    if not re.match(r"^cp(?:\s|$)", line):
        continue
    copied_payload.update(re.findall(r'\$ROOT/([A-Za-z0-9._/-]+)', line))
if copied_payload != PACKAGE_COPY_SOURCES:
    fail(
        "package-skill.sh phải chỉ chép public payload "
        f"{sorted(PACKAGE_COPY_SOURCES)}, đang là {sorted(copied_payload)}"
    )

# --- Ngân sách dòng ------------------------------------------------------

for relative, budget in LINE_BUDGETS.items():
    text = read(relative)
    if not text:
        continue
    count = len(text.splitlines())
    if count > budget:
        fail(f"{relative} dài {count} dòng, vượt ngân sách {budget}")

# --- Mọi file được SKILL.md trỏ tới đều phải tồn tại ---------------------

for target in sorted(set(re.findall(r"`((?:profiles|references|scripts)/[\w./-]+)`", skill))):
    if not (ROOT / target).exists():
        fail(f"SKILL.md trỏ tới file không tồn tại: {target}")

current_version = re.search(r"Bản hiện tại là \*\*([^*]+)\*\*", read("README.md"))
if not current_version or current_version[1] != skill_version:
    fail("README current version lệch SKILL.md")

# --- Kết quả -------------------------------------------------------------

exit_on_errors()

print(f"Gói vietnamizer v{skill_version} hợp lệ, gồm {len(declared)} pattern")
