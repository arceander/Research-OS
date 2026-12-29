# SPDX-License-Identifier: Apache-2.0
import copy
import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from tools.core_check import CoreError, context, report_check, schema

EXAMPLE = Path(__file__).resolve().parents[1] / "examples" / "core-synthetic"

class TestCore(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/"portable-copy"
        shutil.copytree(EXAMPLE,self.root)
    def mutate(self, name, fun):
        path=self.root/(name+".json")
        payload=json.loads(path.read_text(encoding="utf-8"))
        fun(payload)
        path.write_text(json.dumps(payload,ensure_ascii=False),encoding="utf-8")
    def blocked(self, match):
        with self.assertRaisesRegex(CoreError,match):
            report_check(self.root)
    def test_01_schema_well_formed(self):
        self.assertIn("$defs",schema())
    def test_02_valid_relocated_copy(self):
        self.assertEqual(report_check(self.root)["result"],"pass")
    def test_03_minimal_context(self):
        result=context(self.root)
        self.assertEqual(set(result["files"]),{"manifest.json","AGENTS.md","state.json"})
        self.assertNotIn("decisions.json",result["files"])
        self.assertNotIn("evidence.json",result["files"])
        self.assertEqual(result["context"]["state"]["decision_refs"],["DEC-001"])
        self.assertLess(result["total_bytes"],report_check(self.root)["total_bytes"])
    def test_04_selective_decision(self):
        result=context(self.root,decision="DEC-001")
        self.assertEqual(result["context"]["decision"]["id"],"DEC-001")
        self.assertNotIn("evidence.json",result["files"])
    def test_05_selective_evidence_no_artifact(self):
        result=context(self.root,evidence="EV-001")
        self.assertEqual(result["context"]["evidence_reference"]["id"],"EV-001")
        self.assertNotIn("artifacts/fixture.md",result["files"])
        self.assertNotIn("decisions.json",result["files"])
    def test_06_bad_version_blocks(self):
        self.mutate("manifest",lambda x:x["standard"].update(version="1.0.0"))
        self.blocked("schema failure")
    def test_07_mutable_main_reference_blocks(self):
        self.mutate("manifest",lambda x:x["standard"].update(source="https://github.com/arceander/Research-OS/blob/main/specification/SPECIFICATION.md"))
        self.blocked("schema failure")
    def test_08_module_not_implemented_blocks(self):
        self.mutate("manifest",lambda x:x["modules"].append({"id":"example"}))
        self.blocked("schema failure")
    def test_09_authority_change_blocks(self):
        self.mutate("manifest",lambda x:x["authorities"].update(state="untrusted.json"))
        self.blocked("schema failure")
    def test_10_duplicate_key_blocks(self):
        p=self.root/"state.json";p.write_text('{"phase":"a","phase":"b"}',encoding="utf-8")
        self.blocked("duplicate JSON key")
    def test_11_duplicate_decision_blocks(self):
        self.mutate("decisions",lambda x:x["records"].append(copy.deepcopy(x["records"][0])))
        self.blocked("duplicate decision ID")
    def test_12_missing_reference_blocks(self):
        self.mutate("state",lambda x:x.update(decision_refs=["DEC-999"]))
        self.blocked("unresolved state decision reference")
    def test_13_missing_approval_blocks(self):
        self.mutate("decisions",lambda x:x["records"][0].update(approval=None))
        self.blocked("schema failure")
    def test_14_assistant_cannot_be_approver_in_simulation(self):
        self.mutate("decisions",lambda x:x["records"][0]["approval"].update(role="ROLE-ASSISTANT"))
        self.blocked("simulated human role")
    def test_15_proposed_not_approved(self):
        def change(x):
            r=copy.deepcopy(x["records"][0]);r.update(id="DEC-002",status="proposed",approval=None,replaces="DEC-001");x["records"].append(r)
        self.mutate("decisions",change)
        self.assertEqual(report_check(self.root)["result"],"pass")
        self.assertEqual(context(self.root,decision="DEC-001")["context"]["decision"]["status"],"approved")
        self.assertEqual(context(self.root,decision="DEC-002")["context"]["decision"]["status"],"proposed")
    def test_16_approved_replacement_requires_predecessor_superseded(self):
        def change(x):
            r=copy.deepcopy(x["records"][0]);r.update(id="DEC-002",replaces="DEC-001");x["records"].append(r)
        self.mutate("decisions",change)
        self.blocked("superseded predecessor")
    def test_17_valid_replacement(self):
        def change(x):
            r=copy.deepcopy(x["records"][0]);r.update(id="DEC-002",replaces="DEC-001");x["records"][0]["status"]="superseded";x["records"].append(r)
        self.mutate("decisions",change)
        self.assertEqual(report_check(self.root)["decisions"],2)
    def test_18_evidence_cycle_blocks(self):
        self.mutate("evidence",lambda x:x["records"][0].update(derived_from=["EV-001"]))
        self.blocked("cyclic evidence")
    def test_19_tampered_artifact_blocks(self):
        path=self.root/"artifacts/fixture.md";path.write_text("changed fixture",encoding="utf-8")
        self.blocked("checksum mismatch")
    def test_20_traversal_blocks(self):
        self.mutate("evidence",lambda x:x["records"][0].update(locator="artifacts/../README.md"))
        self.blocked("unsafe relative path")
    def test_21_symlink_blocks(self):
        path=self.root/"artifacts/fixture.md";path.unlink();path.symlink_to(self.root/"README.md")
        self.blocked("symbolic links")
    def test_22_nonadmissible_locator_blocks(self):
        self.mutate("evidence",lambda x:x["records"][0].update(classification="uncertain"))
        self.blocked("schema failure")
    def test_23_no_nonadmissible_context(self):
        self.mutate("evidence",lambda x:x["records"][0].update(classification="uncertain",locator=None))
        with self.assertRaisesRegex(CoreError,"not admissible"):
            context(self.root,evidence="EV-001")
    def test_24_missing_verification_method_blocks(self):
        self.mutate("evidence",lambda x:x["records"][0]["verification"].update(status="verified"))
        self.blocked("schema failure")
    def test_25_invalid_date_blocks(self):
        self.mutate("decisions",lambda x:x["records"][0].update(date="2026-02-31"))
        self.blocked("schema failure")
    def test_26_no_writes(self):
        def snapshot():
            return {str(p.relative_to(self.root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in self.root.rglob("*") if p.is_file()}
        before=snapshot()
        report_check(self.root)
        context(self.root,decision="DEC-001",evidence="EV-001")
        self.assertEqual(before,snapshot())

if __name__=="__main__":
    unittest.main()
