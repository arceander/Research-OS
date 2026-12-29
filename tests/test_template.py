# SPDX-License-Identifier: Apache-2.0
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from tools.template_pack import create, ROOT, verify, dump

def snapshot(root):
    return {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in root.rglob("*") if p.is_file()}

def manifest(root):
    return json.loads((root/"manifest.json").read_text())

class TemplateTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.base=Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
        self.a=self.base/"alpha"
        self.b=self.base/"beta"

    def test_core_only(self):
        self.assertEqual(create(self.a,"SYN-ALPHA")["result"],"pass")
        m=manifest(self.a)
        self.assertEqual(m["modules"],[])
        self.assertEqual(m["governance"]["permissions"],[])
        self.assertEqual(m["default_instance_visibility"],"private")
        self.assertFalse((self.a/"modules").exists())
        self.assertEqual(json.loads((self.a/"decisions.json").read_text())["records"],[])
        self.assertFalse((self.a/".incomplete").exists())

    def test_mixed_and_empty_records(self):
        result=create(self.b,"SYN-BETA",["mixed","qualitative","quantitative"])
        self.assertEqual(result["active"],["mixed","qualitative","quantitative"])
        self.assertEqual(result["records"],0)
        self.assertEqual(len(json.loads((self.b/"decisions.json").read_text())["records"]),3)
        self.assertFalse((self.b/"modules/literature").exists())

    def test_all_modules(self):
        self.assertEqual(len(create(self.a,"SYN-ALL",["literature","design","quantitative","qualitative","mixed","publication"])["active"]),6)

    def test_invalid_selection_no_output(self):
        for selected in (["mixed"],["invalid"],["design","design"]):
            with self.subTest(selected=selected), self.assertRaises(ValueError):
                create(self.a,"SYN-ALPHA",selected)
            self.assertFalse(self.a.exists())

    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            create(self.a,"real-project")
        self.assertFalse(self.a.exists())

    def test_existing_destination_untouched(self):
        self.a.mkdir()
        (self.a/"marker").write_text("unchanged")
        previous=snapshot(self.a)
        with self.assertRaises(ValueError):
            create(self.a,"SYN-ALPHA")
        self.assertEqual(previous,snapshot(self.a))

    def test_two_instances_independent(self):
        create(self.a,"SYN-ALPHA")
        create(self.b,"SYN-BETA",["quantitative","qualitative","mixed"])
        before=snapshot(self.b)
        state=json.loads((self.a/"state.json").read_text())
        state["summary"]="Cambio local de prueba"
        dump(self.a/"state.json",state)
        self.assertEqual(verify(self.a)["result"],"pass")
        self.assertEqual(snapshot(self.b),before)
        self.assertNotEqual(manifest(self.a)["instance_id"],manifest(self.b)["instance_id"])
        self.assertNotEqual((self.a/"artifacts/initialization.md").read_bytes(),(self.b/"artifacts/initialization.md").read_bytes())
        for original in (self.a,self.b):
            exported=self.base/(original.name+"-export")
            shutil.copytree(original,exported)
            self.assertEqual(verify(exported)["result"],"pass")
            self.assertEqual(snapshot(original),snapshot(exported))

    def test_relocated_offline_cli_and_selective_context(self):
        create(self.a,"SYN-ALPHA",["literature"])
        shutil.copytree(self.a,self.b)
        moved=self.base/"moved"
        self.a.rename(moved)
        before=snapshot(self.b)
        result=subprocess.run([sys.executable,"-B",str(self.b/"_research_os/verify.py"),"."],cwd=self.b,check=True,capture_output=True,text=True)
        self.assertEqual(json.loads(result.stdout)["result"],"pass")
        context=subprocess.run([sys.executable,"-B",str(self.b/"_research_os/tools/module_check.py"),"context",".","--module","literature"],cwd=self.b,check=True,capture_output=True,text=True)
        self.assertEqual(len(json.loads(context.stdout)["files"]),5)
        self.assertEqual(before,snapshot(self.b))

    def test_frozen_source_and_bundle_digests(self):
        create(self.a,"SYN-ALPHA")
        frozen=self.a/"_research_os/specification/SPECIFICATION.md"
        frozen.write_text("changed")
        with self.assertRaises(ValueError):
            verify(self.a)

    def test_manifest_version_tampering(self):
        create(self.a,"SYN-ALPHA")
        m=manifest(self.a);m["standard"]["source"]=m["standard"]["source"].replace(json.loads((ROOT/"template/source-lock.json").read_text())["source_commit"],"0"*40)
        dump(self.a/"manifest.json",m)
        with self.assertRaises(ValueError):
            verify(self.a)

    def test_contract_tampering(self):
        create(self.a,"SYN-ALPHA",["literature"])
        p=self.a/"modules/literature/contract.json"
        p.write_text("{}")
        with self.assertRaises(ValueError):
            verify(self.a)

    def test_incomplete_blocked(self):
        create(self.a,"SYN-ALPHA")
        (self.a/".incomplete").touch()
        with self.assertRaises(ValueError):
            verify(self.a)

    def test_source_change_does_not_change_existing_instance(self):
        # Reconstruct a separate copy of the exact source inputs, create from it,
        # then change and move that source. The instance must still verify.
        source=self.base/"source"
        lock=json.loads((ROOT/"template/source-lock.json").read_text())
        paths=set(lock["files"]) | set(lock["source_inputs"]) | set(lock["template_files"]) | {"template/source-lock.json"}
        for path in paths:
            target=source/path
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/path,target)
        subprocess.run([sys.executable,"-B",str(source/"tools/template_pack.py"),str(self.a),"--id","SYN-ALPHA"],cwd=source,check=True,capture_output=True,text=True)
        before=snapshot(self.a)
        (source/"specification/SPECIFICATION.md").write_text("different later source")
        blocked=subprocess.run([sys.executable,"-B",str(source/"tools/template_pack.py"),str(self.b),"--id","SYN-BETA"],cwd=source,capture_output=True,text=True)
        self.assertNotEqual(blocked.returncode,0)
        self.assertFalse(self.b.exists())
        source.rename(self.base/"source-unavailable")
        self.assertEqual(verify(self.a)["result"],"pass")
        self.assertEqual(before,snapshot(self.a))

if __name__=="__main__":
    unittest.main()
