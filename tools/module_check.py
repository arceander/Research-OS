# SPDX-License-Identifier: Apache-2.0
"""Local synthetic-only module profile validator; no authorization or scientific verification."""
from __future__ import annotations
import argparse
import copy
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys
from jsonschema import Draft202012Validator
try:
    from .core_check import Reader, CoreError, check_shape, check_core_data, indexed, require_refs, acyclic
except ImportError:
    from core_check import Reader, CoreError, check_shape, check_core_data, indexed, require_refs, acyclic

ROOT = Path(__file__).resolve().parents[1]
PROFILE = "0.1.0-draft.1"
IDS = ("literature", "design", "quantitative", "qualitative", "mixed", "publication")
# Portable authoritative shape; cross-file relationships are checked below.
SHAPES = json.loads((ROOT / "modules" / "module.schema.json").read_text(encoding="utf-8"))
Draft202012Validator.check_schema(SHAPES)
ENTRY, CONTRACT, RECORDS = (SHAPES["$defs"][key] for key in ("entry","contract","records"))
EVIDENCE_KINDS = {"synthesis","result","finding","claim","integration"}

def shape(value, schema, label):
    if not Draft202012Validator(schema).is_valid(value):
        raise CoreError("invalid "+label+" shape")

def parse_manifest(reader):
    m = reader.json("manifest.json")
    if not isinstance(m,dict) or m.get("module_profile") != PROFILE:
        raise CoreError("unsupported synthetic module profile")
    shape(m.get("modules"), {"type":"array","items":ENTRY}, "module entries")
    entries = indexed(m["modules"],"module")
    base = copy.deepcopy(m)
    del base["module_profile"]
    base["modules"] = []
    check_shape(base,"manifest")
    return m, base, entries

def validate(root):
    reader = Reader(root)
    m, base, entries = parse_manifest(reader)
    # The unchanged base schema is used on the strictly checked base portion only.
    check_core_data(reader, base)
    ds = indexed(reader.json("decisions.json")["records"], "decision")
    ev = indexed(reader.json("evidence.json")["records"], "evidence")
    contracts, records = {}, {}
    authorities = set(base["authorities"])
    active = {i for i,e in entries.items() if e["status"]=="active"}
    for i,e in entries.items():
        path = f"modules/{i}/contract.json"
        c = reader.json(path)
        shape(c, CONTRACT, "contract")
        if reader.hashes[path] != e["contract_sha256"]:
            raise CoreError("contract digest mismatch")
        if c["id"] != i or c["version"] != e["version"] or m["standard"]["version"] not in c["standard_versions"] or m["core_version"] not in c["core_versions"]:
            raise CoreError("incompatible contract version")
        if c["authority"] in authorities or c["authority"] != "module."+i:
            raise CoreError("authority collision or invalid namespace")
        authorities.add(c["authority"])
        if c["output"] != f"modules/{i}/records.json":
            raise CoreError("invalid module authority path")
        if c["sensitivity"] != "synthetic-only; no real records, credentials, personal or pseudonymized data":
            raise CoreError("unsupported sensitivity policy")
        if not set(c["permissions_requested"]) <= {"read:decisions","read:evidence","read:module."+i,"record_progress:module."+i}:
            raise CoreError("unsupported requested permission")
        d = ds.get(e["decision_ref"])
        if not d or d["status"] != "approved" or d["scope"] != f"module:{i}:{e['status']}":
            raise CoreError("missing approved lifecycle decision")
        contracts[i] = c
        payload = reader.json(c["output"])
        shape(payload, RECORDS, "records")
        for r in payload["records"]:
            if not re.fullmatch(re.escape(i)+r":[0-9]{3,}",r["id"]) or r["id"] in records:
                raise CoreError("invalid or duplicate record ID")
            expected = c["record_kinds"].get(r["kind"])
            if expected is None or set(expected) != set(r["fields"]):
                raise CoreError("unknown record type or incompatible fields")
            require_refs(r["decision_refs"],ds,"module decision")
            require_refs(r["evidence_refs"],ev,"module evidence")
            if any(ev[x]["classification"] != "admissible" for x in r["evidence_refs"]):
                raise CoreError("module evidence not admissible")
            if r["kind"] in EVIDENCE_KINDS and not r["evidence_refs"]:
                raise CoreError("evidence reference required")
            records[r["id"]] = r
    graph = {}
    for i,c in contracts.items():
        graph[i] = list(c["dependencies"])
        for dep, versions in c["dependencies"].items():
            if dep not in entries or entries[dep]["version"] not in versions:
                raise CoreError("missing or incompatible dependency")
            if i in active and dep not in active:
                raise CoreError("active module has retired dependency")
    acyclic(graph, "module dependency")
    for r in records.values():
        require_refs(r["module_refs"],records,"module record")
        if r["kind"]=="integration" and r["id"].startswith("mixed:"):
            linked = {x.split(":")[0] for x in r["module_refs"]}
            if not {"quantitative","qualitative"} <= linked:
                raise CoreError("mixed integration needs both strands")
    return {"result":"pass","scope":"synthetic module structure and references only",
            "active":sorted(active),"retired":sorted(set(entries)-active),
            "records":len(records),"files":reader.reads,"total_bytes":sum(reader.reads.values())}

def validate_transition(before, after):
    """Compare two complete synthetic snapshots, without writing either."""
    validate(before)
    result = validate(after)
    old, new = Reader(before), Reader(after)
    a, _, ae = parse_manifest(old)
    b, _, be = parse_manifest(new)
    if a["instance_id"] != b["instance_id"] or a["standard"] != b["standard"] or a["core_version"] != b["core_version"]:
        raise CoreError("transition changes fixed instance or standard")
    if not set(ae) <= set(be):
        raise CoreError("module removal would lose lifecycle history")
    historical = indexed(old.json("decisions.json")["records"],"historical decision")
    decisions = indexed(new.json("decisions.json")["records"],"decision")
    old_evidence = indexed(old.json("evidence.json")["records"],"historical evidence")
    new_evidence = indexed(new.json("evidence.json")["records"],"evidence")
    # This is a lifecycle comparison, not a general decision-edit API. A valid
    # snapshot alone does not establish that its historical decisions are intact.
    require_refs(historical, decisions, "historical decision")
    consolidated = {"approved", "superseded", "revoked"}
    for did, previous in historical.items():
        if previous["status"] not in consolidated:
            continue
        current = decisions[did]
        linked = set(previous["evidence_refs"])
        if previous["approval"] is not None:
            linked.add(previous["approval"]["record_ref"])
        if any(key not in new_evidence or old_evidence[key] != new_evidence[key] for key in linked):
            raise CoreError("historical decision evidence changed during lifecycle transition")
        if current == previous:
            continue
        if (previous["status"] != "approved" or current["status"] != "superseded"
                or {**current, "status": previous["status"]} != previous):
            raise CoreError("historical decision changed during lifecycle transition")
        # A replacement is explicit and new, with a distinct newly recorded
        # approval reference. Structure is not proof of actual human authority.
        successor = [d for key, d in decisions.items() if key not in historical
                     and d["status"] == "approved" and d["replaces"] == did]
        if (len(successor) != 1 or successor[0]["approval"]["record_ref"] in old_evidence):
            raise CoreError("historical decision replacement requires a fresh approval reference")
    for i, prev in ae.items():
        current = be[i]
        if any(prev[k] != current[k] for k in ("version","contract_sha256","configuration")):
            raise CoreError("version or configuration migration is not a lifecycle transition")
        require_refs([prev["decision_ref"]],decisions,"historical lifecycle decision")
        if prev["status"] != current["status"]:
            if prev["decision_ref"] == current["decision_ref"]:
                raise CoreError("transition requires fresh decision")
            path = f"modules/{i}/records.json"
            if old.text(path) != new.text(path):
                raise CoreError("lifecycle transition must preserve records")
    if any(be[i]["status"] != "active" for i in set(be)-set(ae)):
        raise CoreError("new module must be activated, not introduced retired")
    return {"result":"pass","scope":"synthetic lifecycle snapshot comparison","active":result["active"],"retired":result["retired"]}

def context(root, module=None):
    """Selective context, NOT full validation or permission checking."""
    reader = Reader(root)
    m, base, entries = parse_manifest(reader)
    out = {"entry":reader.text("AGENTS.md"),"manifest":m,"state":reader.json("state.json")}
    check_shape(out["state"],"state")
    if module:
        if module not in entries or entries[module]["status"] != "active":
            raise CoreError("module is not active")
        e=entries[module]
        path=f"modules/{module}/contract.json"
        c=reader.json(path)
        shape(c, CONTRACT,"contract")
        if c["id"]!=module or c["version"]!=e["version"] or c["output"]!=f"modules/{module}/records.json" or reader.hashes[path]!=e["contract_sha256"] or m["standard"]["version"] not in c["standard_versions"] or m["core_version"] not in c["core_versions"]:
            raise CoreError("contract mismatch")
        payload=reader.json(c["output"])
        shape(payload,RECORDS,"records")
        out["contract"]=c
        out["records"]=payload
    return {"scope":"synthetic selective retrieval, not full validation","context":out,"files":reader.reads,"total_bytes":sum(reader.reads.values())}

def write_json(path, obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

def demo(destination, selected):
    """Build NEW synthetic test fixture only, no edits to an existing instance."""
    selected=list(selected)
    if len(set(selected))!=len(selected) or not set(selected)<=set(IDS):
        raise CoreError("unknown or duplicate demo module")
    if "mixed" in selected and not {"quantitative","qualitative"} <= set(selected):
        raise CoreError("mixed requires quantitative and qualitative")
    destination=Path(destination)
    if destination.exists() or destination.is_symlink():
        raise CoreError("destination must not exist")
    shutil.copytree(ROOT/"examples/core-synthetic",destination)
    m=json.loads((destination/"manifest.json").read_text())
    m["instance_id"]="SYN-MODULES-CARDS"
    m["module_profile"]=PROFILE
    ds=json.loads((destination/"decisions.json").read_text())
    for i,slug in enumerate(selected,2):
        folder=destination/"modules"/slug
        folder.mkdir(parents=True)
        shutil.copyfile(ROOT/"modules"/slug/"contract.json",folder/"contract.json")
        shutil.copyfile(ROOT/"examples/modules-synthetic"/(slug+".json"),folder/"records.json")
        decision=copy.deepcopy(ds["records"][0])
        decision.update(id=f"DEC-{i:03}",subject="Activación ficticia "+slug, scope=f"module:{slug}:active",proposal="Activar solo en laboratorio",rationale="Prueba de composición; no autorización real.")
        ds["records"].append(decision)
        m["modules"].append({"id":slug,"version":PROFILE,"status":"active","configuration":{},"contract_sha256":hashlib.sha256((folder/"contract.json").read_bytes()).hexdigest(),"decision_ref":decision["id"]})
    write_json(destination/"manifest.json",m)
    write_json(destination/"decisions.json",ds)
    for name in ("README.md","AGENTS.md"):
        p=destination/name
        p.write_text(p.read_text(encoding="utf-8")+"\nPerfil experimental de módulos: consultar manifest.json; solo recuperar registros de módulo activo cuando sean necesarios. Las decisiones de ciclo de vida son ficticias. Usar module_check.py para este perfil, no core_check.py. No usar datos reales.\n",encoding="utf-8")
    return validate(destination)

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("command",choices=["validate","context","demo","transition"])
    p.add_argument("instance",type=Path)
    p.add_argument("--module")
    p.add_argument("--before",type=Path)
    p.add_argument("--select",nargs="*",choices=IDS)
    args=p.parse_args(argv)
    try:
        if (args.module and args.command!="context") or (args.select is not None and args.command!="demo") or ((args.before is not None) != (args.command=="transition")):
            raise CoreError("invalid option for command")
        if args.command=="demo":
            out=demo(args.instance,IDS if args.select is None else args.select)
        elif args.command=="transition":
            out=validate_transition(args.before,args.instance)
        elif args.command=="context":
            out=context(args.instance,args.module)
        else:
            out=validate(args.instance)
        print(json.dumps(out,ensure_ascii=False,indent=2))
        return 0
    except CoreError as e:
        print("BLOCKED: "+str(e),file=sys.stderr)
        return 1
    except (OSError,ValueError,TypeError):
        print("BLOCKED: invalid local input",file=sys.stderr)
        return 1
if __name__=="__main__":
    raise SystemExit(main())
