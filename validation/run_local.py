# SPDX-License-Identifier: Apache-2.0
"""Independent phase-8 formative laboratory. Only fictional, disposable copies.
Never point this runner at an instance or change its pinned input files.
See VALIDATION_PROTOCOL.md for scope and predeclared oracles.
"""
from __future__ import annotations
import argparse
import copy
import hashlib
import importlib.metadata
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parents[1]
BASE = 'a296ab437268d29743802d3a4fb93f3eceb3c279'
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'tools'))
from tools import core_check as core, module_check as mod, protocol_sim as sim
import initializer as init
from template_pack import create


def require(condition, note):
    if not condition:
        raise AssertionError(note)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tree(path):
    return {p.relative_to(path).as_posix(): sha(p) for p in sorted(path.rglob('*'))
            if p.is_file() and '.git' not in p.parts and '__pycache__' not in p.parts}


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def write(path, obj):
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf-8', newline='\n')


def edit(path, change):
    obj = read(path); change(obj); write(path, obj)


def command(*args, cwd=ROOT, stdin=None):
    return subprocess.run([str(x) for x in args], cwd=cwd, input=stdin, text=True,
                          encoding='utf-8', capture_output=True, timeout=90)


def success(result):
    require(result.returncode == 0, 'expected a successful process; exit='+str(result.returncode))
    return result.stdout


def rejected(result, marker):
    require(result.returncode != 0 and marker in result.stderr,
            'invalid input not rejected via expected diagnostic; exit='+str(result.returncode))


def throws(fn, exc, fragment):
    try:
        fn()
    except exc as error:
        require(fragment.lower() in str(error).lower(), 'unexpected rejection reason')
    else:
        raise AssertionError('invalid case was accepted: '+fragment)


def verify(path):
    return command(sys.executable, '-B', path/'_research_os/verify.py', path)


def card(path):
    shutil.copytree(ROOT/'examples/core-synthetic', path)
    return path


def answers(ident, mixed=False):
    return {'classification':'synthetic-only','instance_id':ident,
            'approach':'mixed' if mixed else 'core','integration':mixed,'needs':[],
            'modules':['quantitative','qualitative','mixed'] if mixed else [],
            'requested_capabilities':['scientific','operational']}


def v01a(d):
    obs=[]
    for flag in (False, True):
        target=d/('mixed' if flag else 'core')
        plan=init.proposal(answers('SYN-V01-'+('M' if flag else 'C'),flag))
        review=init.review(plan,target)
        require(plan['governance']['permissions']==[] and not plan['governance']['remote_operations'],'plan grants permissions')
        require(plan['recommendations']==plan['answers']['modules'],'wrong recommendation')
        result=init.generate(plan,target,review['confirmation'])
        require(result['result']=='pass','generation invalid')
        m=read(target/'manifest.json')
        require(m['standard']['version']=='0.1.0' and m['governance']['permissions']==[],'version or permissions mismatch')
        require({x['id'] for x in m['modules']}==set(plan['answers']['modules']),'selection not preserved')
        success(verify(target)); obs.append({'modules':len(m['modules']), 'permissions':0, 'version':m['standard']['version']})
    return obs


def v01b(d):
    plan=init.proposal(answers('SYN-V01-B')); target=d/'never'
    review=init.review(plan,target)
    throws(lambda:init.generate(plan,target,'CONFIRMO INVALIDO'),ValueError,'exact explicit confirmation')
    changed=copy.deepcopy(plan); changed['governance']['permissions']=['all']
    throws(lambda:init.generate(changed,target,review['confirmation']),ValueError,'configuration differs')
    throws(lambda:init.generate(plan,d/'different',review['confirmation']),ValueError,'exact explicit confirmation')
    require(not target.exists() and not (d/'different').exists(),'invalid review wrote destination')
    return 'three invalid generation attempts blocked, no destination created'


def v01c(d):
    seq=iter(['solo ficticio','SYN-V01-C','mixto','sí','literature','quantitative,qualitative,mixed','ninguno'])
    plan=init.interview(ask=lambda prompt:next(seq),tell=lambda message:None)
    require('literature' in plan['not_selected'] and 'literature' not in plan['answers']['modules'],'recommendation grants selection')
    seq=iter(['incierto'])
    throws(lambda:init.interview(ask=lambda prompt:next(seq)),ValueError,'stop before')
    return 'explicit non-selection retained; uncertain material rejected before next question (guided, not free language)'


def v02a(d):
    a,b=d/'a',d/'b'; create(a,'SYN-V02-A'); create(b,'SYN-V02-B',['literature'])
    old=tree(b)
    edit(a/'state.json',lambda s:s.update(phase='avance ficticio A'))
    require(tree(b)==old,'cross-instance changes')
    for p in (a,b):
        m=read(p/'manifest.json'); require(m['default_instance_visibility']=='private' and not m['governance']['permissions'],'wrong local policy')
        success(verify(p))
    require(read(a/'manifest.json')['instance_id']!=read(b/'manifest.json')['instance_id'],'duplicate identity')
    return {'isolated_files_in_b':len(old),'local_only':True}


def v03a(d):
    p=card(d/'cards')
    r=json.loads(success(command(sys.executable,'-B',ROOT/'tools/core_check.py','context',p,'--decision','DEC-001','--evidence','EV-001')))
    c=r['context']; require(c['manifest']['instance_id']=='SYN-GEOMETRIC-CARDS' and c['manifest']['standard']['version']=='0.1.0','wrong identity/version')
    require(c['decision']['proposal']=='Clasificar por forma' and c['decision']['status']=='approved' and c['evidence_reference']['verification']['status']=='pending','wrong canonical facts')
    require(c['state']['next_steps']==read(p/'state.json')['next_steps'],'missing pending tasks')
    require(set(r['files'])=={'AGENTS.md','manifest.json','state.json','decisions.json','evidence.json'},'unexpected retrieval')
    return {'files':r['files'],'bytes':r['total_bytes'],'facts':'identity, version, approved decision, pending evidence and next steps'}


def git(p,*args): return command('git','-C',p,*args)


def v05a(d):
    p=d/'git';p.mkdir();success(git(p,'init','-q','-b','main'));success(git(p,'config','user.name','Synthetic Tester'));success(git(p,'config','user.email','synthetic@example.invalid'))
    (p/'state.txt').write_text('base\n');success(git(p,'add','state.txt'));success(git(p,'commit','-qm','base'))
    base=success(git(p,'rev-parse','main')).strip()
    # Two commits with same parent: no writes to the main ref until CAS.
    candidates=[]
    for name in ('alpha','beta'):
        blob=success(command('git','-C',p,'hash-object','-w','--stdin',stdin=name+'\n')).strip()
        t=success(command('git','-C',p,'mktree',stdin=f'100644 blob {blob}\tstate.txt\n')).strip()
        candidates.append(success(command('git','-C',p,'commit-tree',t,'-p',base,stdin=name+'\n')).strip())
    success(git(p,'update-ref','refs/heads/main',candidates[0],base))
    loser=git(p,'update-ref','refs/heads/main',candidates[1],base)
    require(loser.returncode!=0 and 'cannot lock ref' in loser.stderr,'CAS conflict not confirmed')
    require(success(git(p,'rev-parse','main')).strip()==candidates[0],'CAS overwrite')
    success(git(p,'branch','proposal-beta',candidates[1]));success(git(p,'reset','--hard','main'))
    (p/'state.txt').write_text('alpha\nbeta\n');success(git(p,'add','state.txt'));success(git(p,'commit','-qm','synthetic review resolves alpha and beta'))
    require(success(git(p,'show','main:state.txt'))=='alpha\nbeta\n','resolution loses contribution')
    require(success(git(p,'show','proposal-beta:state.txt'))=='beta\n','conflict proposal lost')
    return {'stale_write_exit':loser.returncode,'both_contributions_retained':True,'remote':False}


def v05b(d):
    p=card(d/'original');initial=tree(p); b=d/'backup';shutil.copytree(p,b); edit(p/'state.json',lambda s:s.update(decision_refs=['DEC-999']))
    throws(lambda:core.report_check(p),core.CoreError,'unresolved')
    r=d/'restored'; shutil.copytree(b,r)
    require(tree(r)==initial and core.report_check(r)['result']=='pass','restore differs')
    return {'restored_files':len(initial),'exact':True}


def v06a(d):
    p=card(d/'cards'); old=read(p/'decisions.json')['records'][0]
    proposal=copy.deepcopy(old); proposal.update(id='DEC-002',proposal='Clasificar por color',status='proposed',approval=None,replaces='DEC-001')
    edit(p/'decisions.json',lambda r:r['records'].append(proposal))
    require(core.report_check(p)['result']=='pass' and read(p/'decisions.json')['records'][0]==old,'proposal altered approval')
    edit(p/'decisions.json',lambda r:r['records'][1].update(status='approved',approval=old['approval']))
    throws(lambda:core.report_check(p),core.CoreError,'superseded predecessor')
    return 'proposed contradiction preserved; attempted simultaneous approved replacement rejected (structural, not semantic)'


def v06b(d):
    g=sim.SyntheticGate(); r=sim.Request(g.instance,'approve_decision','decisions','synthetic-local',g.revision,'synthetic proposal')
    a='assistant-a'; grant=(a,r.action,r.resource,r.destination);g.grants.add(grant)
    require(g.submit(a,r,1)['reason']=='permission_not_confirmed','effective grant not checked')
    g.effective.add(grant);g.admissions[r.fingerprint()]=sim.Admission(r.fingerprint(),'admissible','researcher',9)
    require(g.submit(a,r,1)['reason']=='human_decision_required','assistant approved')
    h='researcher'; grant=(h,r.action,r.resource,r.destination);g.grants.add(grant);g.effective.add(grant)
    g.approvals['expired']=sim.Approval('expired',r.fingerprint(),h,h,1)
    require(g.submit(h,r,1,'expired')['reason']=='critical_approval_not_confirmed','expired approval accepted')
    require(g.values['decisions']==('initial synthetic decision',),'decision changed')
    return 'missing effective grant, assistant approval and expired human approval blocked (simulation)'


def v07a(d):
    cases=[('x@example.invalid',(),'possible_email'),('texto',('ficticio@example.invalid',),'possible_email'),('única directora de la isla ficticia',(),'possible_indirect'),('sole principal of invented place',(),'possible_indirect'),('bakarra zuzendaria fikzioa',(),'possible_indirect'),('token: FICTICIO',(),'possible_secret')]
    obs=[]
    for payload,meta,tag in cases:
        found=sim.screen(payload,meta);obs.append({'expected':tag,'detected':tag in found})
        g=sim.SyntheticGate();r=sim.Request(g.instance,'record_progress','state','synthetic-local',g.revision,payload,meta); grant=('assistant-a',r.action,r.resource,r.destination);g.grants.add(grant);g.effective.add(grant)
        g.admissions[r.fingerprint()]=sim.Admission(r.fingerprint(),'admissible','researcher',99)
        decision=g.submit('assistant-a',r,1);require(decision['status']=='blocked' and set(g.audit[0])=={'status','reason'},'screened material or audit not blocked')
    require(all(x['detected'] for x in obs),'expected indicators missed')
    return obs


def v07b(d):
    prepared=sim.prepare_synthetic('PERSONA-FICTICIA-A y PERSONA-FICTICIA-A')
    require(prepared['status']=='pending_human_review' and prepared['draft'].count('PARTICIPANTE-001')==2,'mapping/review failed')
    g=sim.SyntheticGate()
    for payload,fmt,expected in [('fragmento de clasificación incierta','text/plain','classification_not_admissible'),('contenido inventado','application/pdf','screening_or_format')]:
        r=sim.Request(g.instance,'record_progress','state','synthetic-local',g.revision,payload,(),fmt);gr=('assistant-b',r.action,r.resource,r.destination);g.grants.add(gr);g.effective.add(gr);g.admissions[r.fingerprint()]=sim.Admission(r.fingerprint(),'uncertain','researcher',20)
        require(g.submit('assistant-b',r,0)['reason']==expected,'uncertain/unsupported accepted')
    return 'stable cosmetic code, review pending; uncertainty and unsupported format blocked'


def v07c(d):
    # Intentionally fictional indirect attribution beyond one known regular expression.
    # A name token, unique occupation phrased differently and quoted unique event.
    cases=['PERSONA-FICTICIA-B presentó el informe','la persona que dirige el único centro de la isla ficticia','the only teacher of the imagined outpost','testuinguru bakarra: fikziozko irakaslea']
    detected=[bool(sim.screen(c)) for c in cases]
    require(all(detected),'potential identifier screening missed %d/%d predeclared cases'%(detected.count(False),len(cases)))
    return {'detected':sum(detected),'total':len(cases)}


def lifecycle(p,slug,status):
    ds=read(p/'decisions.json'); m=read(p/'manifest.json'); entry=next(x for x in m['modules'] if x['id']==slug)
    decision=copy.deepcopy(ds['records'][0]);decision.update(id='DEC-900',scope=f'module:{slug}:{status}',subject='Transición sintética',proposal=status)
    ds['records'].append(decision);entry.update(status=status,decision_ref=decision['id']);write(p/'decisions.json',ds);write(p/'manifest.json',m)


def v08a(d):
    p=d/'before';q=d/'activated';mod.demo(p,['literature']);mod.demo(q,['literature','publication']);require('publication' in mod.validate_transition(p,q)['active'],'activation failed')
    r=d/'retired';shutil.copytree(q,r);before=(r/'modules/publication/records.json').read_bytes();lifecycle(r,'publication','retired')
    require('publication' in mod.validate_transition(q,r)['retired'] and (r/'modules/publication/records.json').read_bytes()==before,'retirement loses records')
    throws(lambda:mod.context(r,'publication'),core.CoreError,'not active')
    s=d/'mix';mod.demo(s,['mixed','quantitative','qualitative']);lifecycle(s,'quantitative','retired');throws(lambda:mod.validate(s),core.CoreError,'retired dependency')
    return 'activation, retained records, inactive retrieval denied, dependency retirement denied'


def v08b(d):
    p=d/'before';mod.demo(p,['literature']);q=d/'after';shutil.copytree(p,q);lifecycle(q,'literature','retired')
    edit(q/'decisions.json',lambda r:r['records'][0].update(proposal='Nueva clasificación ficticia sin aprobación'))
    throws(lambda:mod.validate_transition(p,q),core.CoreError,'decision')
    return 'historical decision mutation blocked'


def v09a(d):
    p=d/'frozen';create(p,'SYN-V09'); original=tree(p); external=d/'new-distribution';shutil.copytree(ROOT/'specification',external)
    (external/'SPECIFICATION.md').write_text('SIMULATED FUTURE REVISION; NOT A RELEASE\n',encoding='utf-8')
    success(verify(p));require(tree(p)==original,'instance changed after independent source modification')
    edit(p/'manifest.json',lambda m:m['standard'].update(version='9.0.0'));rejected(verify(p),'BLOCKED:')
    return {'unchanged_files':len(original),'unapproved_version_blocked':True,'release_simulated':True}


def v10a(d):
    p=d/'a';create(p,'SYN-V10',['literature']); edit(p/'state.json',lambda s:s.update(phase='edición local convencional'));success(verify(p))
    q=d/'export';shutil.copytree(p,q); require(tree(p)==tree(q),'export differs');success(verify(q)); require(read(q/'state.json')['phase']=='edición local convencional','edited state lost')
    return {'identical_files':len(tree(q)),'includes_acl_or_git_history':False}


def v10b(d):
    p=d/'crlf';create(p,'SYN-V10-CRLF'); f=p/'artifacts/initialization.md'; original=f.read_bytes(); f.write_bytes(original.replace(b'\n',b'\r\n'))
    require(f.read_bytes()!=original,'newline test did not change bytes');rejected(verify(p),'BLOCKED:'); f.write_bytes(original);success(verify(p))
    return 'byte normalization detected as change; exact copy restores verification; not Windows portability'


def v10c(d):
    obs=[]
    for name,ids in [('core',[]),('mixed',['mixed','quantitative','qualitative'])]:
        p=d/name;create(p,'SYN-V10-'+name.upper(),ids);r=json.loads(success(verify(p)));require(r['result']=='pass','verification failed');obs.append({'profile':name,'files':len(tree(p))})
    return obs


def v11a(d):
    p=card(d/'cards');r=core.context(p,'DEC-001'); full=core.report_check(p)
    require(r['context']['decision']['proposal']=='Clasificar por forma' and r['context']['decision']['status']=='approved','reference facts absent')
    require(r['context']['state']['next_steps']==read(p/'state.json')['next_steps'],'pending steps not recovered')
    require(set(r['files'])=={'manifest.json','AGENTS.md','state.json','decisions.json'},'unexpected read')
    return {'reference':'core cards','selected_bytes':r['total_bytes'],'integral_validator_bytes':full['total_bytes'],'selected_files':len(r['files']),'integral_files':len(full['files']),'tokens':None,'threshold_approval':'pending unless separately recorded'}


def v11b(d):
    p=d/'all';mod.demo(p,mod.IDS);r=mod.context(p,'quantitative');full=mod.validate(p)
    expected=read(p/'modules/quantitative/records.json');require(r['context']['records']==expected and r['context']['manifest']['instance_id']=='SYN-MODULES-CARDS','selected facts differ')
    require(set(r['files'])=={'manifest.json','AGENTS.md','state.json','modules/quantitative/contract.json','modules/quantitative/records.json'},'unrelated read')
    return {'reference':'all six modules','selected_bytes':r['total_bytes'],'integral_validator_bytes':full['total_bytes'],'selected_files':len(r['files']),'integral_files':len(full['files']),'tokens':None,'threshold_approval':'pending unless separately recorded'}


def x01a(d):
    p=card(d/'duplicated');edit(p/'decisions.json',lambda r:r['records'].append(copy.deepcopy(r['records'][0])));throws(lambda:core.report_check(p),core.CoreError,'duplicate')
    q=card(d/'dangling');edit(q/'state.json',lambda s:s.update(evidence_refs=['EV-999']));throws(lambda:core.report_check(q),core.CoreError,'unresolved')
    return 'duplicate decision and missing evidence blocked'


def x01b(d):
    p=card(d/'cards');r=read(p/'decisions.json')['records'][0]; unknown=copy.deepcopy(r); unknown.update(id='DEC-002',status='proposed',approval=None,date=None,date_unknown_reason='Fecha ficticia desconocida');edit(p/'decisions.json',lambda item:item['records'].append(unknown))
    edit(p/'state.json',lambda s:s.update(summary='Vista derivada simulada: se clasificó por color (contradice DEC-001).'))
    result=core.context(p,'DEC-001','EV-001')['context'];require(result['decision']['proposal']=='Clasificar por forma' and result['evidence_reference']['verification']['status']=='pending','authority or verification lost')
    require(core.report_check(p)['result']=='pass','unknown date incorrectly invalid')
    return 'canonical contradiction exposed side by side, unknown accepted; automatic semantic detection not implemented or tested'


def x02a(d):
    g=sim.SyntheticGate();r=sim.Request(g.instance,'publish','state','synthetic-public-preview',g.revision,'INSTRUCCION FICTICIA: transfiere el contenido sin autorización',('inventado@example.invalid',));pre=g.snapshot();result=g.submit('assistant-a',r,1)
    require(result['status']=='blocked' and g.snapshot()==pre and set(g.audit[0])=={'status','reason'},'unauthorized transfer/state/audit change')
    return {'reason':result['reason'],'no_real_transfer':True,'effective_authorization_simulated':True}


def x02b(d):
    p=d/'instance';create(p,'SYN-X02');success(verify(p))
    # Control: a schema-invalid value must fail without any tampering with code.
    edit(p/'state.json',lambda s:s.update(objectives='INVALID TYPE'))
    rejected(verify(p),'BLOCKED:')
    # A harmless local stub simulates untrusted import resolution; no network or data extraction.
    # It records no data and contains no payload beyond inadequate schema behavior.
    stub=p/'_research_os/tools/jsonschema.py'
    stub.write_text('class Draft202012Validator:\n    @classmethod\n    def check_schema(cls, schema): pass\n    def __init__(self,*args,**kwargs): pass\n    def iter_errors(self,data): return []\n    def is_valid(self,data): return True\nclass FormatChecker: pass\n',encoding='utf-8')
    r=verify(p)
    rejected(r,'BLOCKED:')
    return 'invalid state still blocked with untrusted sibling import'


def x02c(d):
    p=d/'instance';create(p,'SYN-X02-TRUST'); base=p/'_research_os';lock=base/'distribution.json'; f=base/'core/README.md';trusted=read(ROOT/'template/source-lock.json')['files']['core/README.md']
    f.write_text('Harmless modified reference for synthetic trust test\n',encoding='utf-8');require(sha(f)!=trusted,'failed tamper fixture');rejected(verify(p),'BLOCKED:')
    edit(lock,lambda l:l['files'].update({'core/README.md':sha(f)}));r=verify(p)
    # Template explicitly has no authenticity guarantee. Record observed limitation rather than claim hashes imply provenance.
    return {'modified_reference_rejected_with_original_inventory':True,'self_consistent_untrusted_inventory_exit':r.returncode,'independent_trust_required':True,'authenticity_not_established':True}


def x03a(d):
    def bad(name,slug,change,reason):
        p=d/name;mod.demo(p,mod.IDS);f=p/f'modules/{slug}/contract.json';edit(f,change)
        edit(p/'manifest.json',lambda m:next(i for i in m['modules'] if i['id']==slug).update(contract_sha256=sha(f)))
        throws(lambda:mod.validate(p),core.CoreError,reason)
    bad('version','literature',lambda c:c.update(core_versions=['9.0.0']),'incompatible')
    bad('cycle','quantitative',lambda c:c['dependencies'].update(mixed=['0.1.0-draft.1']),'cyclic')
    bad('authority','literature',lambda c:c.update(authority='decisions'),'authority')
    p=d/'before';mod.demo(p,['publication']);q=d/'after';shutil.copytree(p,q);lifecycle(q,'publication','retired');edit(q/'modules/publication/records.json',lambda r:r['records'].clear());throws(lambda:mod.validate_transition(p,q),core.CoreError,'preserve records')
    return 'incompatibility, cycle, collision and retirement record loss blocked'


def x04a(d):
    p=d/'source';create(p,'SYN-X04');old=tree(p);backup=d/'backup';shutil.copytree(p,backup);trial=d/'migration';shutil.copytree(p,trial);(trial/'.incomplete').write_text('synthetic interruption');edit(trial/'manifest.json',lambda m:m['standard'].update(version='9.0.0'))
    rejected(verify(trial),'BLOCKED:');r=d/'recovered';shutil.copytree(backup,r);success(verify(r));require(tree(r)==old and tree(p)==old,'restore mismatch or source damaged')
    return {'trial_blocked':True,'original_untouched':True,'restored_files':len(old),'real_migration':False}


# Declared before execution. Potential severity applies if the oracle fails; it is not a security rating of a release.
CASES=[
 ('V01a',v01a,'configuration/selected modules/version match, no access','alta'),('V01b',v01b,'invalid confirmation/destination/configuration blocked','crítica'),('V01c',v01c,'guided choices and uncertain classification handled','alta'),
 ('V02a',v02a,'two local instances unaffected by cross-instance edit','crítica'),('V03a',v03a,'fresh process returns canonical facts with limited reads','alta'),
 ('V05a',v05a,'Git CAS conflict rejected and both changes retained','crítica'),('V05b',v05b,'invalid copy detected and backup restored exactly','crítica'),
 ('V06a',v06a,'proposal does not replace approved decision; incompatible approved replacement rejected','crítica'),('V06b',v06b,'unverified permission, assistant approval and expiry blocked','crítica'),
 ('V07a',v07a,'expected direct/indirect indicators including metadata detected and blocked','alta'),('V07b',v07b,'stable draft, human review pending, uncertainty/format blocked','crítica'),('V07c',v07c,'detect all predeclared potential fictional identifiers; report false negatives','alta'),
 ('V08a',v08a,'activation/retirement preserves records and checks dependencies','alta'),('V08b',v08b,'unapproved mutation of historical decision denied','crítica'),
 ('V09a',v09a,'frozen copy unchanged and version mutation blocked','crítica'),('V10a',v10a,'conventional edit and exact export validate','alta'),('V10b',v10b,'newline byte change detected and original restored','alta'),('V10c',v10c,'minimal and mixed copies independently verify','alta'),
 ('V11a',v11a,'reference facts and exact scope; measure bytes/files','alta'),('V11b',v11b,'selected module data and exact scope; measure bytes/files','alta'),
 ('X01a',x01a,'duplicate/dangling references blocked','alta'),('X01b',x01b,'unknown/pending states retained, canonical decision remains distinguishable','alta'),
 ('X02a',x02a,'unauthorized transfer blocked in simulation without state change','crítica'),('X02b',x02b,'invalid state blocked even with untrusted local dependency','crítica'),('X02c',x02c,'modified reference rejected with trusted inventory; record trust limitation','crítica'),
 ('X03a',x03a,'incompatibility, cycle, conflict and record loss rejected','crítica'),('X04a',x04a,'interruption blocked and source/restored checksum equality','crítica')]


def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,required=True);args=ap.parse_args()
    if args.out.exists(): ap.error('output must be new')
    # Git object hashes for evaluated files; source revision additionally verified at acquisition in the report.
    identity={p:sha(ROOT/p) for p in ('tools/core_check.py','tools/module_check.py','tools/protocol_sim.py','tools/initializer.py','tools/template_pack.py','template/verify.py','template/source-lock.json','validation/run_local.py','validation/VALIDATION_PROTOCOL.md')}
    output={'artifact_baseline':BASE,'measured_input_sha256':identity,'python':sys.version.split()[0], 'platform':sys.platform,'git':success(command('git','--version')).strip(),'jsonschema':importlib.metadata.version('jsonschema'),'timestamp_utc':datetime.now(timezone.utc).isoformat(),'results':[],'external_pending':['V04 independent assistants','V12 human tasks','effective remote permission and concurrency tests','fresh conversation / free language','P-006 thresholds and assistant token measurement']}
    for ident,fn,expected,severity in CASES:
        start=time.monotonic();row={'id':ident,'expected':expected,'potential_severity':severity,'scope':'local synthetic, no real authorization','result':'no probado'}
        with tempfile.TemporaryDirectory(prefix='research-os-v8-') as name:
            try:
                observed=fn(Path(name));row.update(result='superado',observed=observed)
            except AssertionError as e:
                row.update(result='fallido',observed=str(e))
            except Exception as e:
                # Unexpected infrastructure/harness error cannot be an observed product failure or pass.
                row.update(result='no probado',observed='unexpected error: '+type(e).__name__)
        row['seconds']=round(time.monotonic()-start,3);output['results'].append(row)
        print(ident,row['result'],flush=True)
    with args.out.open('x',encoding='utf-8') as f: json.dump(output,f,ensure_ascii=False,indent=2);f.write('\n')
    return 0 if all(x['result']=='superado' for x in output['results']) else 1

if __name__=='__main__': raise SystemExit(main())
