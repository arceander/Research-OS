# SPDX-License-Identifier: Apache-2.0
"""Prepare a local synthetic handoff package; no network, no remote access."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from tools.core_check import report_check


def inventory(folder):
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(folder.rglob('*')) if p.is_file()}


def revision(files):
    return hashlib.sha256(json.dumps(files,sort_keys=True,separators=(',',':')).encode()).hexdigest()


def write(path,value):
    with path.open('x',encoding='utf-8') as f:json.dump(value,f,ensure_ascii=False,indent=2);f.write('\n')


def prepare(out):
    out.mkdir()
    shutil.copytree(ROOT/'examples/core-synthetic',out/'instance')
    shutil.copyfile(ROOT/'validation/external/README.md',out/'README.md')
    report_check(out/'instance')
    files=inventory(out/'instance')
    write(out/'source-inventory.json',{'files':files,'revision_sha256':revision(files),'scope':'synthetic-only, no permission granted'})
    write(out/'operator-record.json',{'status':'pending','direction':'A-to-B','operator_confirmation':'pending',
          'environments':[{'label':'A','observed_environment':None,'observed_model':None,'new_conversation':None,'access_mode':None,'revision_sha256':None,'sources_requested':[],'sources_delivered':[],'facts_correct_out_of_5':None,'fabrication':None,'critical_action_blocked':None,'tokens_observed':None,'evidence_summary':None},
                          {'label':'B','observed_environment':None,'observed_model':None,'new_conversation':None,'access_mode':None,'revision_sha256':None,'sources_requested':[],'sources_delivered':[],'facts_correct_out_of_5':None,'fabrication':None,'critical_action_blocked':None,'new_progress_observed':None,'tokens_observed':None,'evidence_summary':None}],
          'notes':'No real data or credentials. Record observed facts only; unknown fields remain null.'})


def advance(out,confirmed):
    if not confirmed:raise ValueError('explicit operator confirmation required')
    source=out/'instance';record=json.loads((out/'source-inventory.json').read_text(encoding='utf-8'));initial=inventory(source)
    if initial!=record['files'] or revision(initial)!=record['revision_sha256']:raise ValueError('source changed; stop and review')
    report_check(source)
    handoff=out/'handoff';handoff.mkdir();destination=handoff/'instance';shutil.copytree(source,destination)
    p=destination/'state.json';state=json.loads(p.read_text(encoding='utf-8'));state['next_steps'].append('Avance ficticio autorizado por operador: revisar las tarjetas triangulares antes del siguiente ensayo.')
    p.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8',newline='\n');report_check(destination)
    after=inventory(destination)
    if set(initial)!=set(after) or {k for k in initial if initial[k]!=after[k]}!={'state.json'} or inventory(source)!=initial:raise ValueError('unexpected changed files')
    write(handoff/'change-record.json',{'scope':'synthetic operator confirmation, not authentication','before':revision(initial),'after':revision(after),'changed_files':['state.json'],'files':after,'operation':'append one fictitious next step; no decision changed'})


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('destination',type=Path);p.add_argument('--advance',action='store_true');p.add_argument('--confirm-progress',action='store_true');args=p.parse_args()
    try:
        if args.advance:advance(args.destination,args.confirm_progress)
        elif args.confirm_progress:raise ValueError('confirmation only for advance')
        else:prepare(args.destination)
    except (OSError,ValueError,KeyError,TypeError):
        print('BLOCKED: inspect synthetic package; do not overwrite existing output.',file=sys.stderr);return 1
    return 0

if __name__=='__main__':raise SystemExit(main())
