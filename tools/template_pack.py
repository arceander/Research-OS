# SPDX-License-Identifier: Apache-2.0
"""Create a NEW standalone synthetic Research-OS instance. No network or Git writes."""
from pathlib import Path
import argparse
import copy
import hashlib
import json
import re
import shutil
import sys
import subprocess

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"template"))
from verify import checked_file, digest, load, verify_files, verify

IDS = ("literature","design","quantitative","qualitative","mixed","publication")

def dump(path, obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n",encoding="utf-8",newline="\n")

def create(destination, instance_id, selected=()):
    if not re.fullmatch(r"SYN-[A-Z0-9-]+",instance_id) or len(instance_id)>80:
        raise ValueError("synthetic ID required")
    selected = list(selected)
    if len(set(selected))!=len(selected) or not set(selected)<=set(IDS):
        raise ValueError("unknown or duplicate module")
    if "mixed" in selected and not {"quantitative","qualitative"}<=set(selected):
        raise ValueError("mixed requires quantitative and qualitative")
    selected = [i for i in IDS if i in selected]
    destination=Path(destination)
    if destination.exists() or destination.is_symlink():
        raise ValueError("destination already exists")
    lock = load(ROOT/"template/source-lock.json")
    verify_files(ROOT,lock)
    for name, expected in {**lock["source_inputs"], **lock["template_files"]}.items():
        if digest(checked_file(ROOT,name)) != expected:
            raise ValueError("template input differs from pinned inventory")
    # Copy the approved governance shape; never reuse an old project's records.
    seed = ROOT/"examples/core-synthetic"
    manifest = load(seed/"manifest.json")
    sample_decision = load(seed/"decisions.json")["records"][0]
    evidence = load(seed/"evidence.json")["records"][0]
    manifest.update(instance_id=instance_id,standard={"version":lock["standard_version"],"source":"https://github.com/arceander/Research-OS/blob/"+lock["source_commit"]+"/specification/SPECIFICATION.md"})
    manifest["governance"]["roles"][0]["responsibility"] = "Responsable ficticio de la instancia sintética"
    manifest["governance"]["roles"][1]["responsibility"] = "Asistente simulado sin autoridad científica"
    manifest["governance"]["permissions"] = []
    approval = manifest["governance"]["initialization_approval"]
    artifact = "# Acta ficticia de inicialización\n\n"+instance_id+"\n\nSimulación de aprobación inicial; módulos seleccionados: "+(", ".join(selected) or "ninguno")+". No representa aprobación humana real, datos ni permisos efectivos.\n"
    evidence.update(type="acta sintética", description="Configuración ficticia de "+instance_id,origin="Generada exclusivamente como fixture de Template",locator="artifacts/initialization.md",revision="sha256:"+hashlib.sha256(artifact.encode("utf-8")).hexdigest())
    decisions=[]
    # mkdir is exclusive. A failed operation leaves an explicit incomplete marker;
    # never delete or overwrite a preexisting directory.
    destination.mkdir()
    (destination/".incomplete").write_text("Construcción no verificada\n",encoding="utf-8")
    bundle=destination/"_research_os"
    bundle.mkdir()
    for name in lock["files"]:
        target=bundle/name
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(checked_file(ROOT,name),target)
    dump(bundle/"distribution.json",lock)
    shutil.copyfile(ROOT/"template/verify.py",bundle/"verify.py")
    shutil.copyfile(ROOT/"template/INSTANCE_README.md",destination/"README.md")
    shutil.copyfile(ROOT/"template/INSTANCE_AGENTS.md",destination/"AGENTS.md")
    # Keep license notices inside frozen distribution; no automatic license for instance data.
    (destination/"artifacts").mkdir()
    (destination/evidence["locator"]).write_text(artifact,encoding="utf-8",newline="\n")
    for n,slug in enumerate(selected,1):
        folder=destination/"modules"/slug
        folder.mkdir(parents=True)
        name=f"modules/{slug}/contract.json"
        shutil.copyfile(bundle/name,folder/"contract.json")
        dump(folder/"records.json",{"records":[]})
        decision=copy.deepcopy(sample_decision)
        decision.update(id=f"DEC-{n:03}",subject="Activación ficticia de "+slug, scope=f"module:{slug}:active",proposal="Activar exclusivamente en laboratorio",rationale="Configuración sintética inicial; no permiso efectivo ni decisión científica.",approval=copy.deepcopy(approval))
        decisions.append(decision)
        manifest["modules"].append({"id":slug,"version":lock["module_profile_version"],"status":"active","configuration":{},"contract_sha256":lock["files"][name],"decision_ref":decision["id"]})
    if selected:
        manifest["module_profile"]=lock["module_profile_version"]
    dump(destination/"manifest.json",manifest)
    dump(destination/"state.json",{"objectives":["Comprobar autonomía de "+instance_id],"phase":"inicialización sintética","summary":"Estructura creada para pruebas; no contiene una investigación real.","next_steps":["Revisar el manifiesto y verificar la copia local."],"blockers":[],"decision_refs":[d["id"] for d in decisions],"evidence_refs":[evidence["id"]]})
    dump(destination/"decisions.json",{"records":decisions})
    dump(destination/"evidence.json",{"records":[evidence]})
    result=verify(destination, constructing=True)
    (destination/".incomplete").unlink()
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination",type=Path)
    parser.add_argument("--id",required=True)
    parser.add_argument("--modules",nargs="*",choices=IDS,default=[])
    args=parser.parse_args()
    try:
        print(json.dumps(create(args.destination,args.id,args.modules),ensure_ascii=False,indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError):
        print("BLOCKED: could not create verified synthetic instance; inspect any incomplete output",file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
