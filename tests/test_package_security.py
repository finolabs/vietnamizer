from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_FIXTURE_PATHS = (
    "SKILL.md",
    "LICENSE",
    "README.md",
    "docs",
    "agents",
    "assets",
    ".claude-plugin",
    ".antigravity-plugin",
    "calibration",
    "profiles",
    "references",
    "scripts",
)


class PackageSecurityTest(unittest.TestCase):
    def copy_package_fixture(self, destination: Path) -> Path:
        repo = destination / "vietnamizer"
        repo.mkdir()
        for relative in PACKAGE_FIXTURE_PATHS:
            source = ROOT / relative
            target = repo / relative
            if source.is_dir():
                shutil.copytree(source, target, symlinks=True)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source, target)
        return repo

    def run_packager(
        self,
        repo: Path,
        env: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["bash", "scripts/package-skill.sh"],
            cwd=repo,
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )

    def install_python_shim(self, directory: Path, body: str) -> Path:
        shim_directory = directory / "bin"
        shim_directory.mkdir()
        shim = shim_directory / "python3"
        shim.write_text("#!/usr/bin/env bash\nset -euo pipefail\n" + body, encoding="utf-8")
        shim.chmod(0o755)
        return shim_directory

    def run_archive_validator(
        self,
        repo: Path,
        archive: Path,
        payload_root: Path,
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                "python3",
                "scripts/validate-package.py",
                "--archive",
                str(archive),
                "--payload-root",
                str(payload_root),
            ],
            cwd=repo,
            capture_output=True,
            text=True,
            check=False,
        )

    def run_payload_validator(
        self,
        repo: Path,
        payload_root: Path,
    ) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [
                "python3",
                "scripts/validate-package.py",
                "--payload-root",
                str(payload_root),
            ],
            cwd=repo,
            capture_output=True,
            text=True,
            check=False,
        )

    def run_package_validator(self, repo: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["python3", "scripts/validate-package.py"],
            cwd=repo,
            capture_output=True,
            text=True,
            check=False,
        )

    def run_tell_scanner(self, repo: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            ["bash", "scripts/scan-tells.sh"],
            cwd=repo,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_rejects_payload_symlink_to_file_outside_repository(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            temporary = Path(temporary_directory)
            repo = self.copy_package_fixture(temporary)
            canary = temporary / "release-host-secret.txt"
            canary.write_text("outside-canary-7f3a", encoding="utf-8")
            (repo / "profiles" / "security-probe.md").symlink_to(canary)

            result = self.run_packager(repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            archive = repo / "dist" / "vietnamizer.skill"
            if archive.exists():
                with zipfile.ZipFile(archive) as package:
                    archived_bytes = b"".join(
                        package.read(name)
                        for name in package.namelist()
                        if not name.endswith("/")
                    )
                self.assertNotIn(canary.read_bytes(), archived_bytes)

    def test_payload_roots_keep_their_declared_file_types(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            shutil.rmtree(repo / "profiles")
            (repo / "profiles").write_text("not a directory", encoding="utf-8")

            result = self.run_payload_validator(repo, repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_rejects_antigravity_version_drift(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            manifest_path = repo / ".antigravity-plugin" / "plugin.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["version"] = "0.0.0"
            manifest_path.write_text(
                json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )

            result = self.run_package_validator(repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_validator_rejects_stale_style_registry_pattern_range(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            registry_path = repo / "references" / "style-resolution.md"
            registry = registry_path.read_text(encoding="utf-8")
            registry, replacements = re.subn(
                r"Pattern K1–K\d+",
                "Pattern K1–K5",
                registry,
                count=1,
            )
            self.assertEqual(replacements, 1)
            registry_path.write_text(registry, encoding="utf-8")

            result = self.run_package_validator(repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("registry", result.stderr.lower())

    def test_validator_rejects_style_card_missing_required_field(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            card_path = (
                repo
                / "profiles"
                / "personal-blog"
                / "styles"
                / "personal-narrative.md"
            )
            card = card_path.read_text(encoding="utf-8")
            card = card.replace("- **Cách kết:**", "- **Điểm dừng:**", 1)
            card_path.write_text(card, encoding="utf-8")

            result = self.run_package_validator(repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("personal-narrative", result.stderr)
            self.assertIn("Cách kết", result.stderr)

    def test_validator_rejects_malformed_card_list_items(self) -> None:
        variants = {
            "missing purpose": ("trả lời một khách `customer-reply`", "`customer-reply`"),
            "comma separator": ("`persuasive-marketing`; trả lời", "`persuasive-marketing`, trả lời"),
            "extra single-word id": ("`review-comment`.", "`review-comment` `blog`."),
            "double space separator": ("`persuasive-marketing`; trả lời", "`persuasive-marketing`;  trả lời"),
        }
        for name, (old, new) in variants.items():
            with self.subTest(variant=name), tempfile.TemporaryDirectory() as temporary_directory:
                repo = self.copy_package_fixture(Path(temporary_directory))
                skill_path = repo / "SKILL.md"
                skill = skill_path.read_text(encoding="utf-8")
                self.assertIn(old, skill)
                skill_path.write_text(skill.replace(old, new, 1), encoding="utf-8")

                result = self.run_package_validator(repo)

                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn("personal-blog", result.stderr)

    def test_validator_rejects_extra_style_card_file(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            extra_card = (
                repo
                / "profiles"
                / "personal-blog"
                / "styles"
                / "ban-nhap-noi-bo.md"
            )
            extra_card.write_text("Không được đi vào public payload.\n", encoding="utf-8")

            result = self.run_package_validator(repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("ban-nhap-noi-bo.md", result.stderr)

    def test_validator_rejects_extra_reference_file(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            extra_reference = repo / "references" / "ghi-chu-rieng.md"
            extra_reference.write_text(
                "Không được đi vào public payload.\n",
                encoding="utf-8",
            )

            result = self.run_packager(repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("ghi-chu-rieng.md", result.stderr)

    def test_release_payload_rejects_calibration_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))

            result = self.run_payload_validator(repo, repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("Payload phát hành không được chứa thư mục nguồn: calibration", result.stderr)

    def test_validator_rejects_extra_calibration_file(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            extra_calibration = repo / "calibration" / "raw-user-prose.md"
            extra_calibration.write_text(
                "Không được đi vào public payload.\n",
                encoding="utf-8",
            )

            result = self.run_packager(repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("raw-user-prose.md", result.stderr)

    def test_validator_rejects_credential_shaped_payload_content(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            canary = "ghp_" + "A" * 32
            log_path = repo / "calibration" / "LOG.md"
            with log_path.open("a", encoding="utf-8") as log:
                log.write(f"\n{canary}\n")

            result = self.run_packager(repo)

            output = result.stdout + result.stderr
            self.assertNotEqual(result.returncode, 0, output)
            self.assertIn("credential", output.lower())
            self.assertNotIn(canary, output)

    def test_validator_rejects_machine_path_in_payload_content(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            private_path = "/" + "Users" + "/private-account/project"
            log_path = repo / "calibration" / "LOG.md"
            with log_path.open("a", encoding="utf-8") as log:
                log.write(f"\n{private_path}\n")

            result = self.run_packager(repo)

            output = result.stdout + result.stderr
            self.assertNotEqual(result.returncode, 0, output)
            self.assertIn("machine path", output.lower())
            self.assertNotIn(private_path, output)

    def test_packager_rejects_style_card_under_incompatible_profile(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            source = (
                repo
                / "profiles"
                / "enterprise-technical"
                / "styles"
                / "technical-guide.md"
            )
            incompatible = (
                repo
                / "profiles"
                / "personal-blog"
                / "styles"
                / "technical-guide.md"
            )
            shutil.copy2(source, incompatible)

            result = self.run_packager(repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("technical-guide.md", result.stderr)

    def test_default_tell_scan_includes_nested_profile_markdown(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            card_path = (
                repo
                / "profiles"
                / "personal-blog"
                / "styles"
                / "personal-narrative.md"
            )
            with card_path.open("a", encoding="utf-8") as card:
                card.write("\nĐiều quan trọng cần lưu ý rằng đây là probe.\n")

            result = self.run_tell_scanner(repo)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn(
                "profiles/personal-blog/styles/personal-narrative.md",
                result.stdout,
            )

    def test_copy_preserves_a_symlink_created_after_source_validation(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            temporary = Path(temporary_directory)
            repo = self.copy_package_fixture(temporary)
            canary = temporary / "release-host-secret.txt"
            canary.write_text("outside-canary-after-validation", encoding="utf-8")
            marker = temporary / "source-validation-finished"
            saved_skill = temporary / "original-SKILL.md"
            shim_directory = self.install_python_shim(
                temporary,
                "\n".join(
                    [
                        f"if [[ ! -e {shlex.quote(str(marker))} ]]; then",
                        f"  touch {shlex.quote(str(marker))}",
                        f"  mv {shlex.quote(str(repo / 'SKILL.md'))} {shlex.quote(str(saved_skill))}",
                        f"  ln -s {shlex.quote(str(canary))} {shlex.quote(str(repo / 'SKILL.md'))}",
                        "  exit 0",
                        "fi",
                        f"exec {shlex.quote(sys.executable)} \"$@\"",
                    ]
                ),
            )
            env = os.environ.copy()
            env["PATH"] = f"{shim_directory}{os.pathsep}{env['PATH']}"

            result = self.run_packager(repo, env=env)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            archive = repo / "dist" / "vietnamizer.skill"
            if archive.exists():
                self.assertNotIn(canary.read_bytes(), archive.read_bytes())

    def test_failed_archive_validation_keeps_the_previous_release_artifact(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            temporary = Path(temporary_directory)
            repo = self.copy_package_fixture(temporary)
            archive = repo / "dist" / "vietnamizer.skill"
            archive.parent.mkdir()
            previous_release = b"known-good-release-artifact"
            archive.write_bytes(previous_release)
            shim_directory = self.install_python_shim(
                temporary,
                "\n".join(
                    [
                        "if [[ \" $* \" == *\" --archive \"* ]]; then",
                        "  exit 9",
                        "fi",
                        f"exec {shlex.quote(sys.executable)} \"$@\"",
                    ]
                ),
            )
            env = os.environ.copy()
            env["PATH"] = f"{shim_directory}{os.pathsep}{env['PATH']}"

            result = self.run_packager(repo, env=env)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertEqual(archive.read_bytes(), previous_release)

    def test_packages_the_existing_regular_payload(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))

            result = self.run_packager(repo)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            archive = repo / "dist" / "vietnamizer.skill"
            with zipfile.ZipFile(archive) as package:
                names = set(package.namelist())
            self.assertIn("vietnamizer/SKILL.md", names)
            self.assertTrue(any(name.startswith("vietnamizer/profiles/") for name in names))
            self.assertTrue(any(name.startswith("vietnamizer/references/") for name in names))
            self.assertFalse(any(name.startswith("vietnamizer/calibration/") for name in names))

    def test_packages_the_license_notice_in_both_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))

            result = self.run_packager(repo)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            for archive_name, license_path in (
                ("vietnamizer.skill", "vietnamizer/LICENSE"),
                ("vietnamizer-claude-org.zip", "LICENSE"),
            ):
                with self.subTest(archive=archive_name):
                    with zipfile.ZipFile(repo / "dist" / archive_name) as package:
                        self.assertIn(license_path, package.namelist())
                        self.assertEqual(package.read(license_path), (repo / "LICENSE").read_bytes())

    def test_packager_rejects_missing_license(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            (repo / "LICENSE").unlink()

            result = self.run_packager(repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("LICENSE", result.stderr)

    def test_packages_exclude_research_advisor_in_both_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))

            result = self.run_packager(repo)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            for archive_name, prefix in (
                ("vietnamizer.skill", "vietnamizer/"),
                ("vietnamizer-claude-org.zip", ""),
            ):
                with zipfile.ZipFile(repo / "dist" / archive_name) as package:
                    names = {
                        name.removeprefix(prefix)
                        for name in package.namelist()
                        if name.startswith(prefix + "advisor/") and not name.endswith("/")
                    }
                    all_names = set(package.namelist())
                self.assertEqual(names, set())
                self.assertFalse(any(name.startswith(prefix + "jev/") for name in all_names))
                self.assertNotIn(prefix + "references/typesafe-advisor.md", all_names)
                self.assertIn(prefix + "references/voice-from-samples.md", all_names)
                self.assertIn(prefix + "references/voice-profile.md", all_names)
                self.assertIn(prefix + "references/voice-analysis.md", all_names)
                self.assertIn(prefix + "references/voice-sources.md", all_names)
                self.assertFalse(any("__pycache__" in name or name.startswith(prefix + "tests/") for name in all_names))
                self.assertFalse(any(name.startswith(prefix + "guard_eval/") or name.startswith(prefix + "eval/") for name in all_names))

    def test_payload_scan_still_rejects_secrets(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            shutil.rmtree(repo / "calibration")
            with (repo / "references/voice-profile.md").open("a") as log:
                log.write("\n" + "sk-" + "test-canary-not-a-real-key-1234567890" + "\n")
            result = self.run_payload_validator(repo, repo)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("credential", result.stderr)

    def test_package_does_not_capture_api_key_from_environment(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            env = os.environ.copy()
            env["EXAMPLE_API_KEY"] = "PACKAGE-SECRET-CANARY-005"

            result = self.run_packager(repo, env=env)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            for archive_name in ("vietnamizer.skill", "vietnamizer-claude-org.zip"):
                archive = repo / "dist" / archive_name
                self.assertNotIn(b"PACKAGE-SECRET-CANARY-005", archive.read_bytes())

    def test_packages_claude_org_upload_with_skill_at_archive_root(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))

            result = self.run_packager(repo)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            archive = repo / "dist" / "vietnamizer-claude-org.zip"
            with zipfile.ZipFile(archive) as package:
                names = set(package.namelist())
            self.assertIn("SKILL.md", names)
            self.assertTrue(any(name.startswith("profiles/") for name in names))
            self.assertTrue(any(name.startswith("references/") for name in names))
            self.assertFalse(any(name.startswith("calibration/") for name in names))
            self.assertFalse(any(name.startswith("vietnamizer/") for name in names))
            self.assertFalse(any(name.startswith(".claude-plugin/") for name in names))
            self.assertNotIn("README.md", names)

    def test_packages_profile_rules_with_their_compatible_style_cards(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))

            result = self.run_packager(repo)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            archive = repo / "dist" / "vietnamizer-claude-org.zip"
            with zipfile.ZipFile(archive) as package:
                names = set(package.namelist())
            expected_files = {
                "profiles/personal-blog/rules.md",
                "profiles/personal-blog/styles/personal-narrative.md",
                "profiles/personal-blog/styles/work-coordination.md",
                "profiles/personal-blog/styles/public-expertise.md",
                "profiles/personal-blog/styles/persuasive-marketing.md",
                "profiles/personal-blog/styles/customer-reply.md",
                "profiles/personal-blog/styles/review-comment.md",
                "profiles/enterprise-technical/rules.md",
                "profiles/enterprise-technical/styles/technical-guide.md",
                "profiles/enterprise-technical/styles/business-operations.md",
                "profiles/enterprise-technical/styles/academic-analysis.md",
                "profiles/enterprise-technical/styles/internal-announcement.md",
                "profiles/enterprise-technical/styles/product-requirements.md",
                "profiles/enterprise-technical/styles/news-report.md",
            }
            actual_profile_files = {
                name
                for name in names
                if name.startswith("profiles/") and not name.endswith("/")
            }
            self.assertEqual(actual_profile_files, expected_files)
            for legacy in ("profiles/blog-ca-nhan.md", "profiles/ky-thuat-doanh-nghiep.md",
                           "profiles/blog-ca-nhan/", "profiles/ky-thuat-doanh-nghiep/",
                           "profiles/personal-blog.md", "profiles/enterprise-technical.md"):
                self.assertNotIn(legacy, names)

    def test_validates_archive_bytes_against_the_staged_payload(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            package_result = self.run_packager(repo)
            self.assertEqual(
                package_result.returncode,
                0,
                package_result.stdout + package_result.stderr,
            )
            archive = repo / "dist" / "vietnamizer.skill"
            payload = Path(temporary_directory) / "payload"
            with zipfile.ZipFile(archive) as package:
                package.extractall(payload)

            result = self.run_archive_validator(repo, archive, payload / "vietnamizer")

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_payload_holds_only_the_prompt_history_script(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))

            result = self.run_packager(repo)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            for archive_name, prefix in (
                ("vietnamizer.skill", "vietnamizer/"),
                ("vietnamizer-claude-org.zip", ""),
            ):
                with zipfile.ZipFile(repo / "dist" / archive_name) as package:
                    names = set(package.namelist())
                scripts = {name for name in names if name.startswith(prefix + "scripts/")}
                self.assertEqual(scripts, {prefix + "scripts/", prefix + "scripts/read-prompt-history.py"})
                code = {name for name in names if name.endswith((".py", ".sh", ".js", ".mjs", ".ts"))}
                self.assertEqual(code, {prefix + "scripts/read-prompt-history.py"})

    def test_validator_rejects_other_script_in_staged_scripts_folder(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            result = self.run_packager(repo)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
            payload = Path(temporary_directory) / "payload"
            with zipfile.ZipFile(repo / "dist" / "vietnamizer.skill") as package:
                package.extractall(payload)
            scripts = payload / "vietnamizer" / "scripts"
            scripts.mkdir(exist_ok=True)
            shutil.copy2(repo / "scripts" / "validate-package.py", scripts / "validate-package.py")

            result = self.run_payload_validator(repo, payload / "vietnamizer")

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("scripts", result.stderr)

    def test_validator_rejects_nested_scripts_in_staged_payload(self) -> None:
        for nested in ("extra/scripts/helper.py", "scripts/helper.txt", "scripts/sub/helper.py", "scripts/sub/a.rb", "scripts/__pycache__/a.pyc", "references/__pycache__/scripts/helper.py", "profiles/helper.py"):
            with self.subTest(nested=nested), tempfile.TemporaryDirectory() as temporary_directory:
                repo = self.copy_package_fixture(Path(temporary_directory))
                result = self.run_packager(repo)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                payload = Path(temporary_directory) / "payload"
                with zipfile.ZipFile(repo / "dist" / "vietnamizer.skill") as package:
                    package.extractall(payload)
                target = payload / "vietnamizer" / nested
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("print(1)\n", encoding="utf-8")

                result = self.run_payload_validator(repo, payload / "vietnamizer")

                self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertIn(nested.rsplit("/", 1)[0], result.stderr)

    def test_validator_rejects_payload_without_the_prompt_history_script(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            self.assertEqual(self.run_packager(repo).returncode, 0)
            payload = Path(temporary_directory) / "payload"
            with zipfile.ZipFile(repo / "dist" / "vietnamizer.skill") as package:
                package.extractall(payload)
            (payload / "vietnamizer" / "scripts" / "read-prompt-history.py").unlink()

            result = self.run_payload_validator(repo, payload / "vietnamizer")

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("scripts/read-prompt-history.py", result.stderr)

    def test_validator_rejects_script_copy_in_packager(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            repo = self.copy_package_fixture(Path(temporary_directory))
            script_path = repo / "scripts" / "package-skill.sh"
            script = script_path.read_text(encoding="utf-8")
            marker = 'python3 "$ROOT/scripts/validate-package.py" --payload-root "$STAGE"'
            self.assertIn(marker, script)
            script = script.replace(
                marker,
                'mkdir -p "$STAGE/scripts"\ncp -P "$ROOT/scripts/validate-package.py" "$STAGE/scripts/"\n' + marker,
                1,
            )
            script_path.write_text(script, encoding="utf-8")

            result = self.run_package_validator(repo)

            self.assertNotEqual(result.returncode, 0, result.stdout + result.stderr)
            self.assertIn("package-skill.sh phải chỉ chép public payload", result.stderr)


if __name__ == "__main__":
    unittest.main()
