import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[3] / "skills/superCoder/scripts/coder_history.py"


class DesignHistoryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "history"
        self.write("22/plans/paths.md", "DSH_HOME=/workspace/dsh-home\ndisk_limit")
        self.write("23/requirement-delivery-summary.md", "聊天界面已交付")
        self.write("23/validation/browser.md", "已发送\n超过会话内存预算")
        self.write("24/decisions/keep-private.md", "DSH_HOME=/tmp/dsh-home")
        self.write("26/decisions/restore.md", "DSH_HOME=/workspace/dsh-home")

    def write(self, path, body):
        dest = self.root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(body)

    def query(self, *args, fail=False):
        proc = subprocess.run([sys.executable, "-B", str(SCRIPT), "--artifact-root", str(self.root), *args],
                              text=True, capture_output=True, timeout=10)
        if fail:
            self.assertNotEqual(0, proc.returncode)
            return
        self.assertEqual(0, proc.returncode, proc.stderr)
        return json.loads(proc.stdout)

    def test_failed_validation_not_in_summary_and_conflicting_decisions(self):
        before = {p: p.read_bytes() for p in self.root.rglob("*.md")}
        result = self.query("--term", "超过会话内存预算", "--term", "DSH_HOME", "--term", "disk_limit")
        hits = {r["path"]: r["lines"] for r in result["candidates"]}
        self.assertEqual(2, hits["23/validation/browser.md"]["超过会话内存预算"])
        self.assertEqual(2, hits["22/plans/paths.md"]["disk_limit"])
        self.assertIn("24/decisions/keep-private.md", hits)
        self.assertIn("26/decisions/restore.md", hits)
        self.assertNotIn("/tmp/dsh-home", str(result))
        self.assertFalse(result["partial"])
        self.assertEqual(before, {p: p.read_bytes() for p in self.root.rglob("*.md")})

    def test_truncation_and_targeted_lookup(self):
        result = self.query("--term", "dsh_home", "--limit", "1")
        self.assertTrue(result["partial"])
        self.assertEqual(1, len(result["candidates"]))
        result = self.query("--term", "dsh_home", "--project", "24")
        self.assertEqual("24/decisions/keep-private.md", result["candidates"][0]["path"])
        self.write("24/analysis/large.md", "x" * 262144 + "missing")
        result = self.query("--term", "missing", "--project", "24")
        self.assertEqual([], result["candidates"])
        self.assertTrue(result["partial"])

    def test_no_path_escape(self):
        outside = self.root.parent / "private.md"
        outside.write_text("external")
        (self.root / "23/validation/link.md").symlink_to(outside)
        (self.root / "23/plans").symlink_to(outside.parent, target_is_directory=True)
        self.assertEqual([], self.query("--term", "external")["candidates"])
        self.query("--term", "external", "--project", "..", fail=True)
        self.query("--term", "", fail=True)
