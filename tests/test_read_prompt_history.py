"""Tests for the packaged script scripts/read-prompt-history.py (spec 033). All data is synthetic."""
import ast
import json
import os
import subprocess
import sys
import tempfile
import time
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "read-prompt-history.py"
TODAY = date.today()
FIRST = (TODAY - timedelta(days=30)).isoformat()
NOW = int(time.time())
PROSE = ("Tôi muốn viết lại đoạn mở đầu cho gọn hơn vì người đọc thường bỏ qua phần giới thiệu dài dòng, "
         "nhưng vẫn phải giữ đủ ý chính và cả ví dụ thứ {} trong bài của tôi, "
         "rồi mới xem tiếp phần sau có cần sửa cách chuyển ý hay không để cả bài đọc liền một mạch từ đầu đến cuối nhé")


def claude(text: str, seconds: int = NOW, pasted: object = None) -> dict:
    return {"display": text, "pastedContents": {} if pasted is None else pasted, "timestamp": seconds * 1000,
            "project": "/x", "sessionId": "s"}


def codex(text: str, seconds: int = NOW) -> dict:
    return {"session_id": "s", "ts": seconds, "text": text}


class PromptHistoryTest(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.home = Path(temporary.name)

    def write(self, host: str, entries: list, tail: str = "") -> Path:
        path = self.home / f".{host}" / "history.jsonl"
        path.parent.mkdir(exist_ok=True)
        path.write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in entries) + tail, encoding="utf-8")
        return path

    def run_script(self, *args: str) -> subprocess.CompletedProcess[str]:
        environment = {**os.environ, "HOME": str(self.home), "USERPROFILE": str(self.home), "PYTHONUTF8": "1"}
        return subprocess.run([sys.executable, "-I", str(SCRIPT), *args], env=environment, cwd=self.home,
                              capture_output=True, text=True, encoding="utf-8", check=False)

    def read(self, *hosts: str, first: str = FIRST, last: str = TODAY.isoformat()) -> tuple[int, dict, str]:
        flags = [part for host in hosts for part in ("--host", host)]
        result = self.run_script(*flags, "--from", first, "--to", last)
        self.assertEqual(result.stderr, "")
        return result.returncode, json.loads(result.stdout), result.stdout

    def enough(self, make=claude) -> list:
        # Số viết bằng chữ, để mỗi mục khác nhau mà không thành mã số.
        return [make(PROSE.format("a" * (i % 7 + 1) + "b" * (i // 7 + 1))) for i in range(35)]

    def test_check_opens_nothing_and_names_only_the_fixed_files(self) -> None:
        path = self.write("claude", [])
        path.chmod(0)
        result = self.run_script("--check")
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual({h: v["exists"] for h, v in report["hosts"].items()}, {"claude-code": True, "codex": False})
        self.assertEqual(report["window"], {"from": FIRST, "to": TODAY.isoformat()})

    def test_pasted_commands_and_secrets_never_reach_the_output(self) -> None:
        marker = "BIMATKHONGDUOCLO"
        bad = [
            claude(f"/vietnamizer sửa giúp {marker} " + PROSE.format("c")),
            claude(f"!cat {marker}"),
            claude(f"mật khẩu là {marker} " + PROSE.format("d")),
            claude(f"API_KEY={marker} " + PROSE.format("e")),
            claude(f"dùng sk-{marker}abc123 " + PROSE.format("g")),
            claude(f"-----BEGIN PRIVATE KEY----- {marker} " + PROSE.format("h")),
            claude(f"postgres://user:{marker}@host/db " + PROSE.format("i")),
            claude("khoá Zx9Qw3Er7Ty1Ui5Op2As8Df " + marker + " " + PROSE.format("k")),
            claude("[Pasted text #1 +3 lines]", pasted={"1": {"content": marker}}),
            claude(f"[...Truncated text #1 +90 lines...] {marker} " + PROSE.format("l")),
        ]
        code, report, raw = self.read_after(bad)
        self.assertEqual(code, 0)
        self.assertNotIn(marker, raw)
        dropped = report["hosts"]["claude-code"]["dropped"]
        self.assertEqual((dropped["command"], dropped["secret"], dropped["pasted"]), (2, 6, 2))
        self.assertEqual(report["qualifying_entries"], 35)

    def read_after(self, extra: list) -> tuple[int, dict, str]:
        self.write("claude", self.enough() + extra)
        return self.read("claude-code")

    def test_secrets_in_everyday_wording_are_dropped(self) -> None:
        leaks = ["mật khẩu wifi là hunter2abc", "password của admin là Abc@12345", '{"password": "hunter2"}', "db_password=hunter2",
                 "accessToken=abcdef", "OTP 482913", "mật khẩu mới là hoamai", "mk: hoamai99", "pass Abc@12345", "mk là hoamai",
                 "mã xác nhận là 482913", "mã PIN thẻ 1234", "cvv 123", "khóa API là hoamai", "khoá API là hoamai",
                 "API_KEY abcd1234efgh", "api key của openai: abcd", "clientSecret: abcd", "seed phrase: hoa mai cam",
                 "mysql -phunter2", "đăng nhập bằng admin/Abc@12345", "key aB3dEfGhIjK/mNoPqRs7tUvWx+y9", "token mới abc123xyz"]
        for leak in leaks:
            with self.subTest(leak=leak):
                code, report, raw = self.read_after([claude("LODAU " + leak + " " + PROSE.format("u"))])
                self.assertEqual((code, report["hosts"]["claude-code"]["dropped"]), (0, {"secret": 1}))
                self.assertNotIn("LODAU", raw)

    def test_everyday_words_near_secrets_are_kept(self) -> None:
        for text in ("test pass hết rồi", "từ khóa của bài này", "token đắt quá nên viết gọn lại", "giá 1.500.000.000 đồng",
                     "ai cũng nói vậy.Ai cũng biết", "rồi.Me nói vậy"):
            with self.subTest(text=text):
                _, report, raw = self.read_after([claude(text + " " + PROSE.format("v"))])
                self.assertIn(text, raw)

    def test_paths_with_spaces_and_odd_forms_are_masked(self) -> None:
        for path, tail in (("C:\\Users\\Fio Nguyen\\Desktop\\a.docx", "Nguyen"), ("/home/user/dự án/khách hàng A/hợp đồng.docx", "khách hàng"),
                           ("“/Users/fio/My Docs/khách A”", "Docs"), ("%USERPROFILE%\\Desktop\\a", "Desktop"), ("0912–345–678", "345"),
                           ("0912_345_678", "345"), ("0912/345/678", "345"), ("khachhang.shop", "khachhang"), ("localhost:3000/abc", "3000")):
            with self.subTest(path=path):
                _, _, raw = self.read_after([claude("xem " + path + " " + PROSE.format("w"))])
                self.assertNotIn(tail, raw)

    def test_lone_surrogate_and_newline_flood_are_harmless(self) -> None:
        path = self.write("claude", self.enough() + [claude("\n" * 200000)])
        with path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(claude("LE \ud83d " + PROSE.format("x"))) + "\n")
        start = time.monotonic()
        code, report, raw = self.read("claude-code")
        self.assertEqual((code, report["qualifying_entries"]), (0, 36))
        self.assertLess(time.monotonic() - start, 5)

    def test_codex_inline_pastes_are_dropped_or_cut(self) -> None:
        fenced = "```\nMAUCODE x\n```\n" + PROSE.format("m")
        lines = "\n".join(["DONGDAN một hai ba"] * 6) + "\n" + PROSE.format("n")
        self.write("codex", self.enough(codex) + [codex(fenced), codex(lines), codex("> LOITRICH\n" + PROSE.format("o")),
                                                   codex("DAIQUA " + PROSE.format("p") * 12)])
        code, report, raw = self.read("codex")
        self.assertEqual(code, 0)
        for marker in ("MAUCODE", "DONGDAN", "LOITRICH", "DAIQUA"):
            self.assertNotIn(marker, raw)
        self.assertEqual(report["hosts"]["codex"]["dropped"]["pasted"], 2)
        self.assertEqual(report["hosts"]["codex"]["pasted_parts_removed"], 2)
        self.assertEqual(report["qualifying_entries"], 37)

    def test_masks_paths_urls_emails_phones_and_ids(self) -> None:
        private = ["/Users/an/KhachHang/bao-gia.docx", "~/Du-an/x", "'/Users/an/Tài liệu/hop dong.txt'", "C:\\Users\\an\\x.txt",
                   "src/khach/main.py", "docs/bao-cao", "hop-dong-abc.pdf", "https://vidu.vn/a?b=c", "www.vidu.vn", "vidu.com/x",
                   "an.nguyen@vidu.vn", "@KhachHang.md", "0912 345 678", "+84 912.345.678", "(028) 3812 3456",
                   "079123456789", "1903 4567 8901 23", "123e4567-e89b-12d3-a456-426614174000"]
        self.write("claude", self.enough() + [claude(PROSE.format("q") + f" trước {item} sau") for item in private])
        _, report, raw = self.read("claude-code")
        for item in private:
            self.assertNotIn(item.strip("'"), raw)
        for piece in ("KhachHang", "hop dong", "bao-gia", "vidu", "nguyen", "345", "3812", "426614174000", "main"):
            self.assertNotIn(piece, raw)
        self.assertTrue({"path", "url", "email", "phone", "id", "mention"} <= set(report["hosts"]["claude-code"]["masked"]))

    def test_ordinary_vietnamese_is_not_masked(self) -> None:
        text = PROSE.format("r") + " ngày 14/11/2026, anh/chị và/hoặc em, giảm 20%, 1.500 đơn lúc 9:30, bản 0.16.7"
        _, report, raw = self.read_after([claude(text)])
        self.assertIn(text, json.loads(raw)["entries"])
        self.assertEqual(report["hosts"]["claude-code"]["masked"], {})

    def test_thin_sample_returns_counts_and_no_text(self) -> None:
        self.write("claude", self.enough()[:12] + [claude("ok merge đi nhé")])
        code, report, raw = self.read("claude-code")
        self.assertEqual((code, report["enough"], report["qualifying_entries"]), (3, False, 12))
        self.assertNotIn("entries", report)
        self.assertNotIn("mở đầu", raw)

    def test_repeated_prompts_do_not_reach_the_floor(self) -> None:
        self.write("claude", [claude(PROSE.format("s"))] * 40)
        code, report, _ = self.read("claude-code")
        self.assertEqual((code, report["qualifying_entries"]), (3, 1))

    def test_window_is_enforced(self) -> None:
        old = NOW - 45 * 86400
        self.write("claude", self.enough() + [claude("CUQUA " + PROSE.format("t"), old)])
        _, report, raw = self.read("claude-code")
        self.assertNotIn("CUQUA", raw)
        self.assertEqual(report["hosts"]["claude-code"]["entries_in_window"], 35)
        for first, last in (((TODAY - timedelta(days=31)).isoformat(), TODAY.isoformat()),
                            (FIRST, (TODAY + timedelta(days=1)).isoformat()), (TODAY.isoformat(), FIRST)):
            result = self.run_script("--host", "claude-code", "--from", first, "--to", last)
            self.assertEqual((result.returncode, result.stdout), (2, ""))

    def test_two_hosts_are_counted_apart_and_together(self) -> None:
        self.write("claude", self.enough()[:20])
        self.write("codex", self.enough(codex)[20:])
        code, report, _ = self.read("claude-code", "codex")
        self.assertEqual((code, report["qualifying_entries"]), (0, 35))
        self.assertEqual([report["hosts"][h]["qualifying"] for h in ("claude-code", "codex")], [20, 15])

    def test_unexpected_format_stops_that_host_without_leaking(self) -> None:
        wrong = [{"display": "LOTEXT", "timestamp": NOW * 1000}, {"display": "LOTEXT", "pastedContents": {}, "timestamp": NOW},
                 {"display": 1, "pastedContents": {}, "timestamp": NOW * 1000}, ["LOTEXT"]]
        for entry in wrong:
            with self.subTest(entry=entry):
                self.write("claude", self.enough() + [entry])
                code, report, raw = self.read("claude-code")
                self.assertEqual((code, report["hosts"]["claude-code"]["status"]), (4, "định dạng chưa hỗ trợ"))
                self.assertNotIn("LOTEXT", raw)
                self.assertNotIn("mở đầu", raw)

    def test_half_written_last_line_is_ignored(self) -> None:
        self.write("claude", self.enough(), tail='{"display":"DANGGHI')
        code, _, raw = self.read("claude-code")
        self.assertEqual(code, 0)
        self.assertNotIn("DANGGHI", raw)

    def test_symlink_and_missing_file_are_not_read(self) -> None:
        target = self.home / "other.jsonl"
        target.write_text(json.dumps(claude("LIENKET")) + "\n", encoding="utf-8")
        (self.home / ".claude").mkdir()
        (self.home / ".claude" / "history.jsonl").symlink_to(target)
        code, report, raw = self.read("claude-code", "codex")
        self.assertEqual(code, 4)
        self.assertNotIn("LIENKET", raw)
        self.assertEqual(report["hosts"]["codex"]["status"], "không mở được file")

    def test_no_argument_accepts_a_path(self) -> None:
        for args in (("--host", "/etc/passwd"), ("--file", "/etc/passwd"), ("/etc/passwd",), ("--host", "antigravity")):
            self.assertEqual(self.run_script(*args, "--from", FIRST, "--to", TODAY.isoformat()).returncode, 2)

    def test_writes_nothing(self) -> None:
        self.write("claude", self.enough())
        before = sorted(p.relative_to(self.home) for p in self.home.rglob("*"))
        self.read("claude-code")
        self.assertEqual(before, sorted(p.relative_to(self.home) for p in self.home.rglob("*")))

    def test_source_has_no_network_environment_or_write_access(self) -> None:
        tree = ast.parse(SCRIPT.read_text(encoding="utf-8"))
        modules = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules |= {alias.name for alias in node.names}
            elif isinstance(node, ast.ImportFrom):
                modules.add(node.module)
        self.assertEqual(modules, {"argparse", "collections", "datetime", "json", "math", "os", "pathlib", "re", "stat",
                                   "sys", "unicodedata"})
        calls = {node.attr for node in ast.walk(tree) if isinstance(node, ast.Attribute)}
        self.assertFalse(calls & {"environ", "getenv", "system", "popen", "write_text", "write_bytes", "write", "mkdir",
                                  "unlink", "remove", "rename", "replace_file", "O_WRONLY", "O_RDWR", "O_CREAT"})
        names = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}
        self.assertFalse(names & {"open", "eval", "exec", "__import__", "compile"})


if __name__ == "__main__":
    unittest.main()
