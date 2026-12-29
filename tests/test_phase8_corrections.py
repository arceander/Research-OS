# SPDX-License-Identifier: Apache-2.0
"""Focused regression tests for maintainer-authorized candidate corrections."""
import copy
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from tools import module_check as mod
from tools.core_check import CoreError
from tools.template_pack import create, verify, ROOT


def read(p): return json.loads(p.read_text(encoding='utf-8'))


def write(p, value): p.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')


class HistoricalDecisionTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup);self.base=Path(temp.name)
        self.a=self.base/'a';self.b=self.base/'b'
        mod.demo(self.a,['literature']);shutil.copytree(self.a,self.b)

    def test_existing_decision_content_and_approval_preserved(self):
        p=self.b/'decisions.json';v=read(p);v['records'][0]['rationale']='modified fictional rationale';write(p,v)
        self.assertEqual(mod.validate(self.b)['result'],'pass')
        with self.assertRaisesRegex(CoreError,'historical decision changed'):mod.validate_transition(self.a,self.b)

    def test_historical_approval_evidence_cannot_be_substituted(self):
        p=self.b/'evidence.json';v=read(p);v['records'][0]['origin']='modified fictional provenance';write(p,v)
        self.assertEqual(mod.validate(self.b)['result'],'pass')
        with self.assertRaisesRegex(CoreError,'historical decision evidence'):mod.validate_transition(self.a,self.b)

    def replacement(self, fresh):
        p=self.b/'decisions.json';d=read(p);old=d['records'][0];old['status']='superseded'
        successor=copy.deepcopy(old);successor.update(id='DEC-900',status='approved',replaces=old['id'],proposal='New fictitious classification')
        if fresh:
            evp=self.b/'evidence.json';ev=read(evp);e=copy.deepcopy(ev['records'][0]);e.update(id='EV-900',description='New fictitious separate review record');ev['records'].append(e);write(evp,ev)
            successor['approval']['record_ref']='EV-900';successor['evidence_refs']=['EV-900']
        d['records'].append(successor);write(p,d)

    def test_explicit_replacement_fresh_reference_allowed(self):
        self.replacement(True);self.assertEqual(mod.validate_transition(self.a,self.b)['result'],'pass')

    def test_reused_approval_reference_rejected(self):
        self.replacement(False)
        with self.assertRaisesRegex(CoreError,'fresh approval reference'):mod.validate_transition(self.a,self.b)

    def test_removed_historical_decision_rejected_even_without_current_reference(self):
        p=self.b/'decisions.json';value=read(p);value['records'].pop(0);write(p,value)
        p=self.b/'state.json';s=read(p);s['decision_refs']=[];write(p,s)
        # Module record references may require DEC-001; remove only test fixture references
        # to create a structurally valid but historically incomplete snapshot.
        p=self.b/'modules/literature/records.json';r=read(p)
        for item in r['records']:item['decision_refs']=[x for x in item['decision_refs'] if x!='DEC-001']
        write(p,r)
        self.assertEqual(mod.validate(self.b)['result'],'pass')
        with self.assertRaisesRegex(CoreError,'historical decision'):mod.validate_transition(self.a,self.b)


class TrustedVerifierTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory();self.addCleanup(temp.cleanup);self.base=Path(temp.name);self.p=self.base/'instance';create(self.p,'SYN-PHASE8',['literature']);self.bundle=self.p/'_research_os'

    def cli(self):
        return subprocess.run([sys.executable,'-I','-B',str(ROOT/'template/verify.py'),str(self.p)],capture_output=True,text=True)

    def test_modified_lock_and_document_do_not_authenticate_each_other(self):
        f=self.bundle/'core/README.md';f.write_text('fictional modification');p=self.bundle/'distribution.json';v=read(p);v['files']['core/README.md']=hashlib.sha256(f.read_bytes()).hexdigest();write(p,v)
        with self.assertRaisesRegex(ValueError,'untrusted distribution'):verify(self.p)

    def test_unexpected_import_file_blocked_without_execution(self):
        marker=self.base/'marker';f=self.bundle/'tools/jsonschema.py';f.write_text('from pathlib import Path\nPath('+repr(str(marker))+').touch()\n')
        r=self.cli();self.assertNotEqual(r.returncode,0);self.assertIn('BLOCKED:',r.stderr);self.assertFalse(marker.exists())

    def test_untrusted_verifier_not_executed_when_using_trusted_entrypoint(self):
        marker=self.base/'marker';(self.bundle/'verify.py').write_text('from pathlib import Path\nPath('+repr(str(marker))+').touch()\n')
        r=self.cli();self.assertNotEqual(r.returncode,0);self.assertFalse(marker.exists())

    def test_valid_copy_still_verifies_external_trusted_entrypoint(self):
        r=self.cli();self.assertEqual(r.returncode,0,r.stderr);self.assertEqual(json.loads(r.stdout)['result'],'pass')

    def test_actual_invalid_data_not_accepted(self):
        p=self.p/'state.json';v=read(p);v['objectives']='invalid';write(p,v);r=self.cli();self.assertNotEqual(r.returncode,0);self.assertIn('BLOCKED:',r.stderr)


if __name__=='__main__': unittest.main()
