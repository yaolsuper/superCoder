"""Isolated long-task transitions. Synthetic reviews only exercise evidence guards."""
import copy
import unittest

import test_state_cli as fixtures


class GoalReviewTests(unittest.TestCase):
    setUp = fixtures.StateCliTests.setUp
    tearDown = fixtures.StateCliTests.tearDown
    cli = fixtures.StateCliTests.cli
    input = fixtures.StateCliTests.input
    init = fixtures.StateCliTests.init
    bind = fixtures.StateCliTests.bind

    def first(self):
        state = fixtures.sample_state("CONTROLLED", "GOAL_RESULT")
        state["source_chain"]["mr"] = "mrs/a.md"
        (self.project / "mrs/a.md").write_text("First unit")
        state["checkpoints"].pop("CP5")
        state.update(task_kind="FEATURE", artifact_strategy="MULTI_MR", stage="VERIFYING")
        state["review_group"] = {
            "risk": "routine",
            "plan_digest": fixtures.state_cli.evidence_digest(self.project / "plans/a.md"),
            "units": [{"id": "MR-A", "contract_path": "mrs/a.md", "code_paths": ["app.py"]},
                      {"id": "MR-B", "contract_path": "mrs/b.md", "code_paths": ["extra.py"]}],
        }
        state["next_unit"] = {"unit_id": "MR-B", "contract_path": "mrs/b.md", "contract_revision": 1,
                              "dependency_evidence": [], "cp4": "PASS"}
        state["validation"] = self.bind(copy.deepcopy(state))["validation"]
        return state

    def advance(self, state):
        candidate = copy.deepcopy(state)
        candidate.update(mr_id="MR-B", stage="RUNNING", stage_epoch=2, code_paths=["extra.py"], next_unit=None)
        candidate["source_chain"]["mr"] = "mrs/b.md"
        candidate.pop("validation")
        return candidate

    def transition(self, state):
        return self.cli("transition", "--expected-epoch", str(state["stage_epoch"] - 1), "--input", self.input(state))

    def test_verify_then_review_once_at_goal(self):
        state = self.first()
        self.init(state)
        self.assertNotEqual(0, self.cli("check", "--action", "complete")[0])
        self.assertEqual(0, self.cli("check", "--action", "start-next")[0])
        final = self.advance(state)
        self.assertEqual(0, self.transition(final)[0])
        (self.repo / "extra.py").write_text("value = 2")
        (self.project / "requirement-delivery-summary.md").write_text("Goal summary")
        self.bind(final)
        final.update(stage="ACCEPTED", stage_epoch=3, goal_complete=True)
        final["checkpoints"]["CP5"] = "PASS"
        self.assertEqual("VERIFICATION_STALE", self.transition(final)[1]["issues"][0]["code"])
        digest = self.cli("snapshot")[1]["data"]["goal_code_digest"]
        final["validation"]["goal_code_digest"] = digest
        self.assertEqual("DELIVERY_REVIEW_REQUIRED", self.transition(final)[1]["issues"][0]["code"])
        final["delivery_review"].update(scope_paths=["app.py", "extra.py"], code_digest=digest)
        self.assertEqual(0, self.transition(final)[0])
        self.assertEqual(0, self.cli("check", "--action", "complete")[0])
        (self.repo / "app.py").write_text("value = 3")
        self.assertNotEqual(0, self.cli("check", "--action", "complete")[0])

    def test_no_drift_or_silent_scope_expansion(self):
        state = self.first()
        self.init(state)
        for changes in ({"authorization_ref": "other"}, {"review_group": None}, {"mr_id": "MR-C"},
                        {"code_paths": ["app.py", "extra.py"]}, {"validation": state["validation"]}):
            self.assertNotEqual(0, self.transition({**self.advance(state), **changes})[0])
        (self.project / "plans/a.md").write_text("changed goal")
        self.assertEqual("GOAL_DRIFT", self.cli("check", "--action", "start-next")[1]["issues"][0]["code"])

        blocked = {**state, "stage_epoch": 2, "stage": "BLOCKED"}
        self.assertEqual(0, self.transition(blocked)[0])
        self.assertNotEqual(0, self.cli("check", "--action", "start-next")[0])

    def test_three_units_cannot_skip_middle_after_resume(self):
        state = self.first()
        state["review_group"]["units"].append({"id": "MR-C", "contract_path": "mrs/c.md", "code_paths": ["c.py"]})
        (self.project / "mrs/c.md").write_text("Third unit")
        self.init(state)
        middle = self.advance(state)
        middle["next_unit"] = {**state["next_unit"], "unit_id": "MR-C", "contract_path": "mrs/c.md"}
        final = {**middle, "mr_id": "MR-C", "next_unit": None, "code_paths": ["c.py"],
                 "source_chain": {**middle["source_chain"], "mr": "mrs/c.md"}}
        self.assertNotEqual(0, self.transition(final)[0])
        self.assertEqual(0, self.transition(middle)[0])
        self.assertNotEqual(0, self.cli("check", "--action", "start-next")[0])
        middle.update(stage="VERIFYING", stage_epoch=3, validation=self.bind(copy.deepcopy(middle))["validation"])
        self.assertEqual(0, self.transition(middle)[0])
        final["stage_epoch"] = 4
        self.assertEqual("PATH_GUARD_FAIL", self.transition(final)[1]["issues"][0]["code"])
        final["allowed_paths"] = ["c.py"]
        code, result = self.transition(final)
        self.assertEqual(0, code, result)
        self.assertNotEqual(0, self.cli("check", "--action", "complete")[0])

    def test_reject_unsafe_deferral(self):
        state = self.first()
        for changes in ({"advancement_mode": "STAGED_CHECK"}, {"task_kind": "MIGRATION"},
                        {"execution_mode": "single_mr"}, {"task_kind": "BUG"},
                        {"review_group": {**state["review_group"], "risk": "high"}}):
            self.assertNotEqual(0, self.cli("init", "--input", self.input({**state, **changes}))[0])
        self.init(state)
        for changes in ({"open_findings": ["required"]}, {"review": {"result": "FAIL"}},
                        {"next_unit": {**state["next_unit"], "cp4": "FAIL"}}, {"validation": None}):
            with self.assertRaises(fixtures.state_cli.StateError):
                fixtures.state_cli.guard(self.repo, self.project, {**state, **changes}, "start-next")
        (self.repo / "app.py").write_text("changed after verification")
        self.assertEqual("VERIFICATION_STALE", self.transition(self.advance(state))[1]["issues"][0]["code"])
