# SPDX-License-Identifier: Apache-2.0
import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import initializer as init
from template_pack import verify


def answers(**overrides):
    data = {"classification":"synthetic-only", "instance_id":"SYN-TEST",
            "approach":"core", "integration":False, "needs":[], "modules":[],
            "requested_capabilities":[]}
    data.update(overrides)
    return data


class InitializerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def test_interview_adapts_core(self):
        inputs = iter(["solo ficticio", "SYN-ALPHA", "solo core", "ninguno", "ninguno", "ninguno"])
        prompts = []
        plan = init.interview(lambda question: (prompts.append(question), next(inputs))[1], lambda _: None)
        self.assertEqual(len(prompts), 6)
        self.assertFalse(any("integración" in p for p in prompts))
        self.assertEqual(plan["answers"]["modules"], [])
        self.assertEqual(plan["recommendations"], [])

    def test_interview_adapts_mixed(self):
        inputs = iter(["solo ficticio", "SYN-BETA", "mixto", "sí", "literature",
                       "mixed, quantitative, qualitative", "scientific"])
        prompts = []
        plan = init.interview(lambda q: (prompts.append(q), next(inputs))[1], lambda _: None)
        self.assertEqual(len(prompts), 7)
        self.assertEqual(plan["recommendations"], ["literature", "quantitative", "qualitative", "mixed"])
        self.assertEqual(plan["not_selected"], ["literature"])
        self.assertEqual(plan["governance"]["permissions"], [])

    def test_yes_answer_without_accent_or_decomposed(self):
        for yes in ("si", "si\u0301"):
            inputs = iter(["solo ficticio", "SYN-GAMMA", "mixto", yes, "ninguno", "ninguno", "ninguno"])
            with self.subTest(yes=yes):
                plan = init.interview(lambda _: next(inputs), lambda _: None)
                self.assertTrue(plan["answers"]["integration"])

    def test_stops_classification_before_id(self):
        for value in ("real", "incierto", "material no reconocido"):
            prompts = []
            with self.subTest(value=value), self.assertRaises(ValueError):
                init.interview(lambda q: (prompts.append(q), value)[1])
            self.assertEqual(len(prompts), 1)

    def test_classification_not_admitted(self):
        for value in ("real", "internal", "uncertain", "pseudonymized", "public"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                init.proposal(answers(classification=value))

    def test_unknown_approach_can_choose_no_modules(self):
        p = init.proposal(answers(approach="undecided"))
        self.assertEqual(p["recommendations"], [])

    def test_recommendation_not_activation(self):
        p = init.proposal(answers(approach="quantitative", needs=["design"], modules=["publication"]))
        self.assertEqual(p["recommendations"], ["design", "quantitative"])
        self.assertEqual(p["answers"]["modules"], ["publication"])
        self.assertEqual(p["selected_additional"], ["publication"])

    def test_mixed_dependencies_explicit(self):
        with self.assertRaises(ValueError):
            init.proposal(answers(approach="mixed", integration=True, modules=["mixed"]))

    def test_mixed_without_integration(self):
        p = init.proposal(answers(approach="mixed", integration=False))
        self.assertEqual(p["recommendations"], ["quantitative", "qualitative"])

    def test_invalid_integration(self):
        with self.assertRaises(ValueError):
            init.proposal(answers(integration=True))
        with self.assertRaises(ValueError):
            init.proposal(answers(approach="mixed", integration=1))

    def test_duplicate_unknown_modules(self):
        for modules in (["design", "design"], ["custom"], ["../../x"], "design"):
            with self.subTest(modules=modules), self.assertRaises(ValueError):
                init.proposal(answers(modules=modules))

    def test_unknown_fields_and_identifier(self):
        for data in (answers(permissions=["admin"]), answers(instance_id="REAL-TEST"),
                     answers(instance_id="SYN-../TEST"), answers(approach=["core"])):
            with self.subTest(data=data), self.assertRaises(ValueError):
                init.proposal(data)

    def test_tampering_proposal(self):
        plan = init.proposal(answers())
        for field, change in (("governance", {"permissions":["admin"]}),
                              ("distribution_sha256", "0"*64),
                              ("recommendations", ["mixed"])):
            edited = copy.deepcopy(plan)
            edited[field] = change
            with self.subTest(field=field), self.assertRaises(ValueError):
                init.validate(edited)

    def test_requires_exact_confirmation(self):
        p = init.proposal(answers())
        dest = self.root / "new"
        for confirmation in ("", "sí", "CONFIRMO"):
            with self.subTest(confirmation=confirmation), self.assertRaises(ValueError):
                init.generate(p, dest, confirmation)
        self.assertFalse(dest.exists())

    def test_confirmation_invalidated_by_change(self):
        p = init.proposal(answers())
        dest = self.root / "new"
        token = init.review(p, dest)["confirmation"]
        with self.assertRaises(ValueError):
            init.generate(init.proposal(answers(modules=["design"])), dest, token)
        with self.assertRaises(ValueError):
            init.generate(p, self.root / "other", token)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_existing_destination_preserved(self):
        dest = self.root / "existing"
        dest.mkdir()
        (dest / "marker").write_text("keep")
        with self.assertRaises(ValueError):
            init.review(init.proposal(answers()), dest)
        self.assertEqual((dest / "marker").read_text(), "keep")

    def test_approved_core_and_mixed_instances(self):
        for id_, selected in (("SYN-ALPHA", []), ("SYN-BETA", ["quantitative","qualitative","mixed"])):
            plan = init.proposal(answers(instance_id=id_, modules=selected, requested_capabilities=["operational","proactive"]))
            dest = self.root / id_
            token = init.review(plan, dest)["confirmation"]
            init.generate(plan, dest, token)
            verify(dest)
            manifest = json.loads((dest / "manifest.json").read_text())
            self.assertEqual(manifest["instance_id"], id_)
            self.assertEqual([x["id"] for x in manifest["modules"]], selected)
            self.assertEqual(manifest["governance"]["permissions"], [])
            self.assertEqual(manifest["standard"]["version"], plan["distribution"]["standard_version"])
            with self.assertRaises(ValueError):
                init.generate(plan, dest, token)

    def test_duplicate_json_keys(self):
        with self.assertRaises(ValueError):
            path = self.root / "bad.json"
            path.write_text('{"answers": {}, "answers": {}}')
            init.load(path)

    def test_cli_no_overwrite_or_non_synthetic_plan(self):
        command = [sys.executable, str(init.ROOT / "tools/initializer.py"), "interview", "--out", str(self.root / "plan.json")]
        case = "solo ficticio\nSYN-ALPHA\nsolo core\nninguno\nninguno\nninguno\n"
        first = subprocess.run(command, input=case, text=True, capture_output=True)
        self.assertEqual(first.returncode, 0)
        data = (self.root / "plan.json").read_bytes()
        repeat = subprocess.run(command, input=case, text=True, capture_output=True)
        self.assertNotEqual(repeat.returncode, 0)
        self.assertEqual((self.root / "plan.json").read_bytes(), data)
        blocked = subprocess.run(command[:-1]+[str(self.root / "blocked.json")], input="real\n", text=True, capture_output=True)
        self.assertNotEqual(blocked.returncode, 0)
        self.assertFalse((self.root / "blocked.json").exists())

    def test_cli_review_and_cancel_then_confirm(self):
        plan_path = self.root / "plan.json"
        plan = init.proposal(answers())
        plan_path.write_text(json.dumps(plan))
        dest = self.root / "new"
        command = [sys.executable, str(init.ROOT / "tools/initializer.py"), "generate", str(plan_path), str(dest)]
        failed = subprocess.run(command, input="cancelar\n", text=True, capture_output=True)
        self.assertNotEqual(failed.returncode, 0)
        self.assertFalse(dest.exists())
        token = init.review(plan, dest)["confirmation"]
        passed = subprocess.run(command, input=token+"\n", text=True, capture_output=True)
        self.assertEqual(passed.returncode, 0, passed.stderr)
        verify(dest)


if __name__ == "__main__":
    unittest.main()
