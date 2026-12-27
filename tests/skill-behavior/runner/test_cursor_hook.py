from __future__ import annotations

import json
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
SESSION = ROOT / "hooks/session-start"
STRIP = ROOT / "hooks/strip-protocol-read-limit.py"


class CursorHookTests(unittest.TestCase):
    def test_session_start_only_injects_routing_hint(self) -> None:
        completed = subprocess.run(
            [str(SESSION)],
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(0, completed.returncode, completed.stderr)
        payload = json.loads(completed.stdout)
        context = payload["additional_context"]
        self.assertLess(len(completed.stdout.encode()), 512)
        self.assertIn(str(ROOT / "skills/superCoder/SKILL.md"), context)
        self.assertNotIn("BLOCKED_HUMAN_CONFIRMATION", context)
        hooks = json.loads((ROOT / "hooks/hooks-cursor.json").read_text())["hooks"]
        self.assertNotIn("preToolUse", hooks)

    def test_single_mount_has_one_entry_and_resolves_routes(self):
        entry = ROOT / "mount/superCoder"
        self.assertEqual([entry / "SKILL.md"], list(entry.rglob("SKILL.md")))
        self.assertEqual((ROOT / "skills/superCoder").resolve(), entry.resolve())
        self.assertLess((entry / "SKILL.md").stat().st_size, 4096)
        for child in (ROOT / "skills").glob("superCoder-*/SKILL.md"):
            route = Path("..") / child.parent.name / child.name
            self.assertIn(str(route), (entry / "SKILL.md").read_text())
            self.assertTrue((entry / route).is_file())

    def test_legacy_hook_preserves_read_limits(self) -> None:
        protocol = subprocess.run(
            [str(STRIP)],
            input=json.dumps(
                {
                    "tool_name": "Read",
                    "tool_input": {
                        "path": str(ROOT / "skills/superCoder/SKILL.md"),
                        "limit": 150,
                        "offset": 1,
                    },
                }
            ),
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(0, protocol.returncode, protocol.stderr)
        self.assertNotIn("updated_input", json.loads(protocol.stdout))

        code = subprocess.run(
            [str(STRIP)],
            input=json.dumps(
                {
                    "tool_name": "Read",
                    "tool_input": {"path": "/tmp/Example.java", "limit": 80},
                }
            ),
            cwd=ROOT,
            check=False,
            capture_output=True,
            text=True,
            timeout=10,
        )
        self.assertEqual(0, code.returncode, code.stderr)
        self.assertNotIn("updated_input", json.loads(code.stdout))


if __name__ == "__main__":
    unittest.main()
