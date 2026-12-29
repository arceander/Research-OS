# SPDX-License-Identifier: Apache-2.0
"""Read-only validator/context reader for the synthetic Core v0.1 profile.
Not a privacy, authorization or scientific-veracity checker.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
SCHEMA_PATH = ROOT / "core" / "core.schema.json"
DATA = ("manifest", "state", "decisions", "evidence")
MAX_FILE_BYTES = 1_000_000  # Local prototype resource limit; not a standard requirement.
SHA256 = re.compile(r"sha256:[0-9a-f]{64}\Z")

class CoreError(Exception):
    """An invalid or unsupported local synthetic instance."""

def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise CoreError("duplicate JSON key")
        result[key] = value
    return result

def safe_file(root, relative):
    pure = PurePosixPath(relative)
    if not relative or "\\" in relative or pure.is_absolute() or ":" in relative or any(x in (".", "..") for x in relative.split("/")) or any(not x for x in relative.split("/")):
        raise CoreError("unsafe relative path")
    path = root
    for part in pure.parts:
        path = path / part
        if path.is_symlink():
            raise CoreError("symbolic links are not accepted")
    if not path.is_file() or not path.resolve().is_relative_to(root):
        raise CoreError("missing or non-local file")
    return path

class Reader:
    def __init__(self, root):
        self.root = Path(root).resolve(strict=True)
        if not self.root.is_dir():
            raise CoreError("expected instance directory")
        self.reads = {}
        self.hashes = {}

    def text(self, relative):
        path = safe_file(self.root, relative)
        with path.open("rb") as file:
            data = file.read(MAX_FILE_BYTES + 1)
        if len(data) > MAX_FILE_BYTES:
            raise CoreError("local limit exceeded")
        self.reads[relative] = len(data)
        self.hashes[relative] = hashlib.sha256(data).hexdigest()
        return data.decode("utf-8")

    def json(self, relative):
        return json.loads(self.text(relative), object_pairs_hook=no_duplicates,
                          parse_constant=lambda _: (_ for _ in ()).throw(CoreError("invalid JSON constant")))

def schema():
    result = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(result)
    return result

def check_shape(data, definition=None):
    whole = schema()
    target = whole if definition is None else {
        "$schema": whole["$schema"], "$defs": whole["$defs"],
        "$ref": "#/$defs/" + definition,
    }
    errors = sorted(Draft202012Validator(target, format_checker=FormatChecker()).iter_errors(data),
                    key=lambda error: tuple(map(str, error.absolute_path)))
    if errors:
        # Do not echo values (which may be unexpected or sensitive).
        locations = []
        for err in errors[:20]:
            # Unknown arbitrary dictionary keys are not repeated to the output.
            key = ".".join(str(p) if isinstance(p, int) or p in KNOWN_FIELDS else "?" for p in err.absolute_path)
            locations.append(f"{key or '(root)'}: {err.validator}")
        raise CoreError("schema failure: " + "; ".join(locations))

KNOWN_FIELDS = frozenset(("manifest","state","decisions","evidence","records","id","status","approval","governance","roles","permissions","standard","modules","custom_extensions","locator","revision","classification","date","date_unknown_reason","verification","contribution","replaces","derived_from","decision_refs","evidence_refs"))

def indexed(records, label):
    result = {}
    for record in records:
        if record["id"] in result:
            raise CoreError(f"duplicate {label} ID")
        result[record["id"]] = record
    return result

def require_refs(refs, index, label):
    if any(item not in index for item in refs):
        raise CoreError(f"unresolved {label} reference")

def acyclic(graph, label):
    # Iterative graph traversal avoids recursion in long chains.
    done = set()
    for start in graph:
        active = set()
        stack = [(start, False)]
        while stack:
            node, exiting = stack.pop()
            if exiting:
                active.discard(node)
                done.add(node)
            elif node in active:
                raise CoreError(f"cyclic {label} reference")
            elif node not in done:
                active.add(node)
                stack.append((node, True))
                for parent in graph[node]:
                    if parent not in graph:
                        raise CoreError(f"unresolved {label} reference")
                    stack.append((parent, False))

def report_check(root):
    reader = Reader(root)
    manifest = reader.json("manifest.json")
    check_shape(manifest, "manifest")  # Check the synthetic profile before opening other files.
    return check_core_data(reader, manifest)

def check_core_data(reader, manifest):
    """Validate the base Core data with the caller-supplied base manifest shape."""
    reader.text("AGENTS.md")
    reader.text("README.md")
    data = {"manifest":manifest, **{k:reader.json(k+".json") for k in DATA[1:]}}
    check_shape(data)
    ds = indexed(data["decisions"]["records"], "decision")
    ev = indexed(data["evidence"]["records"], "evidence")
    gov = manifest["governance"]
    roles = indexed(gov["roles"], "role")
    def check_approval(a):
        if a["role"] not in roles or roles[a["role"]]["kind"] != "human-role-simulated":
            raise CoreError("approval requires a declared simulated human role")
        require_refs([a["record_ref"]], ev, "approval")
        if ev[a["record_ref"]]["classification"] != "admissible":
            raise CoreError("approval reference not admissible")
    check_approval(gov["initialization_approval"])
    for p in gov["permissions"]:
        require_refs([p["role"]], roles, "permission role")
    require_refs(data["state"]["decision_refs"], ds, "state decision")
    require_refs(data["state"]["evidence_refs"], ev, "state evidence")
    dgraph = {}
    for d in ds.values():
        require_refs(d["evidence_refs"], ev, "decision evidence")
        if d["approval"] is not None:
            check_approval(d["approval"])
        responsible = d["contribution"]["responsible_role"]
        assistant = d["contribution"]["assistant_role"]
        if responsible not in roles or roles[responsible]["kind"] != "human-role-simulated":
            raise CoreError("decision requires a declared simulated responsible human role")
        if assistant is not None and (assistant not in roles or roles[assistant]["kind"] != "assistant-role-simulated"):
            raise CoreError("contribution has an invalid assistant role")
        dgraph[d["id"]] = [d["replaces"]] if d["replaces"] else []
        if d["replaces"]:
            require_refs([d["replaces"]], ds, "replacement")
            if d["status"] in ("approved","superseded","revoked") and ds[d["replaces"]]["status"] != "superseded":
                raise CoreError("approved replacement requires superseded predecessor")
    acyclic(dgraph, "decision")
    # Superseded records need exactly one effective successor; proposals may reference current decisions.
    successors = {k:0 for k in ds}
    for d in ds.values():
        if d["replaces"] and d["status"] in ("approved","superseded","revoked"):
            successors[d["replaces"]] += 1
    for k,d in ds.items():
        if d["status"] == "superseded" and successors[k] != 1:
            raise CoreError("superseded decision requires exactly one effective successor")
    acyclic({k:v["derived_from"] for k,v in ev.items()}, "evidence")
    for e in ev.values():
        if e["classification"] != "admissible":
            # Safe placeholder only; no locator and no read of external data.
            continue
        if e["locator"] is None:
            continue
        if not e["locator"].startswith("artifacts/") or not SHA256.fullmatch(e["revision"] or ""):
            raise CoreError("synthetic artifact requires local artifacts/ path and SHA-256")
        reader.text(e["locator"])
        if e["revision"] != "sha256:"+reader.hashes[e["locator"]]:
            raise CoreError("artifact checksum mismatch")
    return {"result":"pass","scope":"synthetic structure and consistency only",
            "files":reader.reads,"total_bytes":sum(reader.reads.values()),
            "decisions":len(ds),"evidence":len(ev),
            "limits":"Not a permission, privacy, scientific verification or concurrency test."}

def context(root, decision=None, evidence=None):
    reader = Reader(root)
    manifest = reader.json("manifest.json")
    check_shape(manifest,"manifest")
    entry = reader.text("AGENTS.md")
    anchor = reader.json("state.json")
    check_shape(anchor,"state")
    payload={"entry":entry,"manifest":manifest,"state":anchor}
    if decision:
        records=reader.json("decisions.json")
        check_shape(records,"decisions")
        ds=indexed(records["records"],"decision")
        require_refs([decision],ds,"requested decision")
        payload["decision"]=ds[decision]
    if evidence:
        records=reader.json("evidence.json")
        check_shape(records,"evidence")
        ev=indexed(records["records"],"evidence")
        require_refs([evidence],ev,"requested evidence")
        if ev[evidence]["classification"] != "admissible":
            raise CoreError("requested evidence is not admissible")
        payload["evidence_reference"]=ev[evidence]
    return {"scope":"synthetic selective read; no artifact content or authorization verification",
            "files":reader.reads,"total_bytes":sum(reader.reads.values()),"context":payload}

def main(argv=None):
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command",choices=["validate","context"])
    parser.add_argument("instance",type=Path)
    parser.add_argument("--decision")
    parser.add_argument("--evidence")
    args=parser.parse_args(argv)
    try:
        if args.command=="validate" and (args.decision or args.evidence):
            raise CoreError("selection is only available for context")
        result=report_check(args.instance) if args.command=="validate" else context(args.instance,args.decision,args.evidence)
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 0
    except CoreError as e:
        print(f"BLOCKED: {e}",file=sys.stderr)
        return 1
    except (OSError,ValueError,TypeError):
        print("BLOCKED: unable to read or decode local instance",file=sys.stderr)
        return 1

if __name__=="__main__":
    raise SystemExit(main())
