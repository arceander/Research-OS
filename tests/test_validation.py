# SPDX-License-Identifier: Apache-2.0
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from core_check import CoreError
import history_check
from template_pack import create


def edit(root, name, change):
    path = root / name
    data = json.loads(path.read_text(encoding="utf-8"))
    change(data)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


class HistoryCheckTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.work = Path(temp.name)
        self.before = self.work / "before"
        create(self.before, "SYN-HISTORY", ["quantitative"])

    def after(self, name, change, source=None):
        target = self.work / "after"
        shutil.rmtree(target, ignore_errors=True)
        shutil.copytree(source or self.before, target)
        edit(target, name, change)
        return target

    def assert_blocked(self, name, change, source=None):
        with self.assertRaises(CoreError):
            history_check.compare(source or self.before, self.after(name, change, source))

    def test_additions_and_progress_pass(self):
        def propose(data):
            data["records"].append(dict(data["records"][0], id="DEC-900", status="proposed", approval=None))
        history_check.compare(self.before, self.after("decisions.json", propose))
        history_check.compare(self.before, self.after("state.json", lambda s: s.update(summary="Avance")))

    def test_approved_decision_may_only_close(self):
        history_check.compare(self.before, self.after(
            "decisions.json", lambda d: d["records"][0].update(status="superseded")))
        for change in ({"proposal": "Reescrita"}, {"status": "proposed", "approval": None},
                       {"status": "revoked", "rationale": "Reescrita"}):
            with self.subTest(change=change):
                self.assert_blocked("decisions.json", lambda d: d["records"][0].update(change))

    def test_removed_records_and_approval_evidence(self):
        self.assert_blocked("decisions.json", lambda d: d["records"].pop())
        self.assert_blocked("evidence.json", lambda d: d["records"].pop())
        self.assert_blocked("evidence.json", lambda d: d["records"][0].update(description="Otra"))

    def test_active_module_records_survive_and_retirement_preserves_them(self):
        path = "modules/quantitative/records.json"
        edit(self.before, path, lambda r: r["records"].append({"id": "quantitative:001", "status": "draft"}))
        self.assert_blocked(path, lambda r: r["records"].clear())
        history_check.compare(self.before, self.after(path, lambda r: r["records"][0].update(status="revisado")))
        retiring = self.after(path, lambda r: r["records"].clear())
        edit(retiring, "manifest.json", lambda m: m["modules"][0].update(status="retired"))
        with self.assertRaises(CoreError):
            history_check.compare(self.before, retiring)

    def test_evidence_of_closed_decision_may_only_change_verification(self):
        def cite(data):
            data["records"].append(dict(data["records"][0], id="EV-900"))
        cited = self.work / "cited"
        shutil.copytree(self.before, cited)
        edit(cited, "evidence.json", cite)
        edit(cited, "decisions.json", lambda d: d["records"][0]["evidence_refs"].append("EV-900"))
        history_check.compare(cited, self.after(
            "evidence.json", lambda e: e["records"][-1]["verification"].update(status="verified"), cited))
        self.assert_blocked("evidence.json", lambda e: e["records"][-1].update(description="Otra"), cited)

    def test_retired_module_records_are_frozen(self):
        retired = self.work / "retired"
        shutil.copytree(self.before, retired)
        edit(retired, "manifest.json", lambda m: m["modules"][0].update(status="retired"))
        self.assert_blocked("modules/quantitative/records.json",
                            lambda r: r["records"].append({"id": "quantitative:001"}), retired)
        self.assert_blocked("manifest.json", lambda m: m["modules"].clear(), retired)


if __name__ == "__main__":
    unittest.main()
