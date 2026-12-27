"""Check shipped examples, without claiming real model behavior."""
from pathlib import Path
import unittest

SKILL = Path(__file__).resolve().parents[3] / "skills/superCoder"


class LeaderConfirmationTests(unittest.TestCase):
    def test_examples_are_short_and_ask_once(self):
        guide = (SKILL / "references/shared/leader-confirmation.md").read_text()
        blocks = [b for b in guide.split("\n\n") if b.startswith("> ")]
        self.assertEqual(4, len(blocks))
        for block in blocks:
            with self.subTest(block=block):
                message = block.replace("> ", "")
                self.assertLessEqual(len(message.splitlines()), 4)
                self.assertLessEqual(len(message), 120)
                self.assertEqual(1, message.count("？"))
                self.assertNotRegex(message, r"digest|CP\d|MR-|\.coder|[a-f0-9]{32}|r\d+")
        self.assertIn("开始修复", blocks[0])
        self.assertEqual(1, len(blocks[1].splitlines()))
        self.assertNotIn("开始", blocks[2])

    def test_internal_templates_point_to_one_public_guide(self):
        for name in ("bug-target", "implementation-plan", "human-confirmation"):
            template = (SKILL / f"assets/templates/{name}.md").read_text()
            self.assertIn("leader-confirmation.md", template)
            self.assertNotIn("请确认 <BUG-ID>", template)
