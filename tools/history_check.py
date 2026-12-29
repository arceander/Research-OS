# SPDX-License-Identifier: Apache-2.0
"""Read-only comparison of two synthetic snapshots for lost or rewritten history.

Detection only: it needs a trusted earlier copy, writes nothing and does not
verify who made or authorized a change. Validate each snapshot separately.
"""
import argparse
import json
from pathlib import Path
import sys

try:
    from .core_check import Reader, CoreError, indexed
except ImportError:
    from core_check import Reader, CoreError, indexed

CLOSED = ("approved", "superseded", "revoked")


def records(reader, name):
    return indexed(reader.json(name + ".json")["records"], name)


def compare(before, after):
    old, new = Reader(before), Reader(after)
    old_manifest, new_manifest = old.json("manifest.json"), new.json("manifest.json")
    if old_manifest["instance_id"] != new_manifest["instance_id"]:
        raise CoreError("snapshots belong to different instances")
    approval = old_manifest["governance"]["initialization_approval"]
    if new_manifest["governance"]["initialization_approval"] != approval:
        raise CoreError("initialization approval changed")
    approval_evidence = {approval["record_ref"]}

    old_decisions, new_decisions = records(old, "decisions"), records(new, "decisions")
    closed_evidence = set()
    for ident, previous in old_decisions.items():
        current = new_decisions.get(ident)
        if current is None:
            raise CoreError("decision record removed: " + ident)
        if previous["status"] not in CLOSED:
            continue
        approval_evidence.add(previous["approval"]["record_ref"])
        closed_evidence.update(previous["evidence_refs"])
        closing = previous["status"] == "approved" and current["status"] in CLOSED
        if current != (dict(previous, status=current["status"]) if closing else previous):
            raise CoreError("closed decision rewritten: " + ident)

    old_evidence, new_evidence = records(old, "evidence"), records(new, "evidence")
    for ident, previous in old_evidence.items():
        current = new_evidence.get(ident)
        if current is None:
            raise CoreError("evidence record removed: " + ident)
        if ident in approval_evidence and current != previous:
            raise CoreError("approval evidence rewritten: " + ident)
        # Verification may still progress; what the decision relied on may not.
        if ident in closed_evidence and dict(current, verification=None) != dict(previous, verification=None):
            raise CoreError("decision evidence rewritten: " + ident)

    new_modules = indexed(new_manifest["modules"], "module")
    for module in old_manifest["modules"]:
        current = new_modules.get(module["id"])
        if current is None:
            raise CoreError("module history removed")
        path = f"modules/{module['id']}/records.json"
        if "retired" in (module["status"], current["status"]):
            if old.text(path) != new.text(path):
                raise CoreError("retired module records changed: " + module["id"])
        elif not set(indexed(old.json(path)["records"], "module")) <= set(
                indexed(new.json(path)["records"], "module")):
            raise CoreError("module record removed: " + module["id"])
    return {"result": "pass", "scope": "history preservation between two synthetic snapshots only",
            "decisions": len(old_decisions), "evidence": len(old_evidence)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args(argv)
    try:
        print(json.dumps(compare(args.before, args.after), ensure_ascii=False, indent=2))
        return 0
    except CoreError as error:
        print("BLOCKED: " + str(error), file=sys.stderr)
        return 1
    except (OSError, ValueError, TypeError, KeyError):
        print("BLOCKED: unable to compare local snapshots", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
