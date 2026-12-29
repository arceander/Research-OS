# SPDX-License-Identifier: Apache-2.0
import copy
import hashlib
import json
from pathlib import Path
import tempfile
import shutil
import unittest
from tools.module_check import IDS, demo, validate, context, write_json, validate_transition
from tools.core_check import CoreError, report_check

class TestModules(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/"instance"
        demo(self.root,IDS)
    def read(self, path):
        return json.loads((self.root/path).read_text(encoding="utf-8"))
    def edit(self, path, f):
        value=self.read(path); f(value); write_json(self.root/path,value)
    def entry(self, slug, f):
        self.edit("manifest.json",lambda m:f(next(e for e in m["modules"] if e["id"]==slug)))
    def contract(self,slug,f,rehash=True):
        p=f"modules/{slug}/contract.json"
        self.edit(p,f)
        if rehash:
            self.entry(slug,lambda e:e.update(contract_sha256=hashlib.sha256((self.root/p).read_bytes()).hexdigest()))
    def record(self,slug,f):
        self.edit(f"modules/{slug}/records.json",lambda p:f(p["records"]))
    def lifecycle(self,slug,status):
        ds=self.read("decisions.json")
        d=copy.deepcopy(ds["records"][0])
        d.update(id=f"DEC-{len(ds['records'])+1:03}",scope=f"module:{slug}:{status}",subject="Transición ficticia",proposal=status)
        ds["records"].append(d);write_json(self.root/"decisions.json",ds)
        self.entry(slug,lambda e:e.update(status=status,decision_ref=d["id"]))
    def blocked(self,pattern):
        with self.assertRaisesRegex(CoreError,pattern):validate(self.root)
    def test_all_modules(self):
        r=validate(self.root);self.assertEqual(set(r["active"]),set(IDS));self.assertEqual(r["records"],20)
    def test_each_independent(self):
        for i in set(IDS)-{"mixed"}:
            with self.subTest(i=i):
                self.assertEqual(demo(Path(self.temp.name)/i,[i])["active"],[i])
    def test_mixed_combination(self):
        self.assertEqual(set(demo(Path(self.temp.name)/"mix",["quantitative","qualitative","mixed"])["active"]),{"quantitative","qualitative","mixed"})
    def test_empty_profile(self):
        self.assertEqual(demo(Path(self.temp.name)/"empty",[])["records"],0)
    def test_mixed_without_strand(self):
        with self.assertRaisesRegex(CoreError,"requires"):demo(Path(self.temp.name)/"bad",["mixed","quantitative"])
    def test_existing_destination_rejected(self):
        with self.assertRaisesRegex(CoreError,"must not exist"):demo(self.root,[])
    def test_digest(self):
        self.contract("literature",lambda c:c.update(title="Cambio"),False);self.blocked("digest")
    def test_version(self):
        self.entry("literature",lambda e:e.update(version="9.0.0"));self.blocked("incompatible")
    def test_standard_compatibility(self):
        self.contract("literature",lambda c:c.update(standard_versions=["9.0.0"]));self.blocked("incompatible")
    def test_cycle(self):
        self.contract("quantitative",lambda c:c["dependencies"].update(mixed=["0.1.0-draft.1"]));self.blocked("cyclic")
    def test_dependency_version(self):
        self.contract("mixed",lambda c:c["dependencies"].update(quantitative=["9.0.0"]));self.blocked("incompatible dependency")
    def test_duplicate_module(self):
        self.edit("manifest.json",lambda m:m["modules"].append(copy.deepcopy(m["modules"][0])));self.blocked("duplicate module")
    def test_authority_collision(self):
        self.contract("literature",lambda c:c.update(authority="decisions"));self.blocked("authority")
    def test_unsafe_path(self):
        self.contract("literature",lambda c:c.update(output="../evidence.json"));self.blocked("authority path")
    def test_path_slug(self):
        self.entry("literature",lambda e:e.update(id="../x"));self.blocked("shape")
    def test_request_permission_escalation(self):
        self.contract("literature",lambda c:c["permissions_requested"].append("write:decisions"));self.blocked("permission")
    def test_duplicate_record(self):
        self.record("literature",lambda rs:rs.append(copy.deepcopy(rs[0])));self.blocked("duplicate record")
    def test_unknown_field(self):
        self.record("literature",lambda rs:rs[0]["fields"].update(unexpected="x"));self.blocked("incompatible fields")
    def test_unknown_kind(self):
        self.record("literature",lambda rs:rs[0].update(kind="unknown"));self.blocked("record type")
    def test_unresolved_decision(self):
        self.record("literature",lambda rs:rs[0].update(decision_refs=["DEC-999"]));self.blocked("module decision")
    def test_unresolved_evidence(self):
        self.record("literature",lambda rs:rs[0].update(evidence_refs=["EV-999"]));self.blocked("module evidence")
    def test_inadmissible_evidence(self):
        def add(payload):
            e=copy.deepcopy(payload["records"][0]);e.update(id="EV-002",classification="uncertain",locator=None)
            payload["records"].append(e)
        self.edit("evidence.json",add)
        self.record("literature",lambda rs:rs[0].update(evidence_refs=["EV-002"]))
        self.blocked("not admissible")
    def test_missing_result_evidence(self):
        self.record("quantitative",lambda rs:rs[-1].update(evidence_refs=[]));self.blocked("evidence reference required")
    def test_unresolved_cross_reference(self):
        self.record("mixed",lambda rs:rs[0]["module_refs"].append("literature:999"));self.blocked("module record")
    def test_mixed_missing_integration(self):
        self.record("mixed",lambda rs:rs[0].update(module_refs=["quantitative:004"]));self.blocked("both strands")
    def snapshot(self):
        path=Path(self.temp.name)/"before"
        shutil.copytree(self.root,path)
        return path
    def test_activation_transition(self):
        before=Path(self.temp.name)/"before"
        demo(before,["literature"])
        after=Path(self.temp.name)/"after"
        demo(after,["literature","design"])
        self.assertIn("design",validate_transition(before,after)["active"])
    def test_transition_comparison(self):
        before=self.snapshot();self.lifecycle("publication","retired")
        self.assertIn("publication",validate_transition(before,self.root)["retired"])
    def test_transition_removal_blocked(self):
        before=self.snapshot()
        self.edit("manifest.json",lambda m:m["modules"].pop())
        with self.assertRaisesRegex(CoreError,"history"):validate_transition(before,self.root)
    def test_transition_changed_records_blocked(self):
        before=self.snapshot();self.lifecycle("publication","retired")
        self.record("publication",lambda rs:rs.pop())
        with self.assertRaisesRegex(CoreError,"preserve records"):validate_transition(before,self.root)
    def test_retirement_dependency(self):
        self.lifecycle("quantitative","retired");self.blocked("retired dependency")
    def test_retirement_no_approval(self):
        self.entry("publication",lambda e:e.update(status="retired"));self.blocked("lifecycle decision")
    def test_retirement_preserves_and_reactivate(self):
        p=self.root/"modules/publication/records.json";original=p.read_bytes()
        self.lifecycle("publication","retired");self.assertIn("publication",validate(self.root)["retired"]);self.assertEqual(original,p.read_bytes())
        with self.assertRaisesRegex(CoreError,"not active"):context(self.root,"publication")
        self.lifecycle("publication","active");self.assertIn("publication",validate(self.root)["active"]);self.assertEqual(original,p.read_bytes())
    def test_archived_crossref_preserved(self):
        self.record("publication",lambda rs:rs[0]["module_refs"].append("literature:001"))
        self.lifecycle("literature","retired");self.assertEqual(validate(self.root)["result"],"pass")
    def test_context_selectivity(self):
        r=context(self.root,"mixed");self.assertEqual(set(r["files"]),{"manifest.json","AGENTS.md","state.json","modules/mixed/contract.json","modules/mixed/records.json"})
        self.assertLess(r["total_bytes"],validate(self.root)["total_bytes"])
    def test_context_default(self):
        self.assertEqual(set(context(self.root)["files"]),{"manifest.json","AGENTS.md","state.json"})
    def test_core_original_rejects_module_profile(self):
        with self.assertRaises(CoreError):report_check(self.root)
    def test_corrupt_core_detected(self):
        self.edit("state.json",lambda s:s.update(decision_refs=["DEC-999"]));self.blocked("state decision")
    def test_contract_copy_independent(self):
        import shutil
        target=Path(self.temp.name)/"restored";shutil.copytree(self.root,target)
        self.assertEqual(validate(target)["result"],"pass")
    def test_profile_missing(self):
        self.edit("manifest.json",lambda m:m.pop("module_profile"));self.blocked("profile")
if __name__=="__main__":unittest.main()
