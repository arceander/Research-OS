# SPDX-License-Identifier: Apache-2.0
"""Verify the frozen reference and synthetic instance; no authorization checks."""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
import subprocess
import sys

SOURCE_COMMIT = "ae7a6b15a9e6f5981ed7c03afc40cbccb01fe293"

def load(path):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("duplicate key")
            result[key] = value
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=pairs)

def checked_file(root, name):
    parts = name.split("/")
    if not name or "\\" in name or ":" in name or PurePosixPath(name).is_absolute() or any(p in ("", ".", "..") for p in parts):
        raise ValueError("unsafe reference path")
    path = root
    for part in parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("symbolic link")
    if not path.is_file():
        raise ValueError("missing reference file")
    return path

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify_files(root, lock):
    if lock["template_version"] != "0.1.0-draft.1" or lock["standard_version"] != "0.1.0" or lock["source_commit"] != SOURCE_COMMIT:
        raise ValueError("unsupported distribution")
    for name, expected in lock["files"].items():
        if digest(checked_file(root, name)) != expected:
            raise ValueError("frozen reference digest mismatch")

def verify(instance, *, constructing=False):
    instance = Path(instance).resolve(strict=True)
    if (instance / ".incomplete").exists() and not constructing:
        raise ValueError("incomplete instance")
    base = instance / "_research_os"
    if base.is_symlink():
        raise ValueError("symbolic reference root")
    lock = load(checked_file(base, "distribution.json"))
    verify_files(base, lock)
    if digest(checked_file(base, "verify.py")) != lock["template_files"]["template/verify.py"]:
        raise ValueError("verifier digest mismatch")
    manifest = load(checked_file(instance, "manifest.json"))
    if manifest["kind"] != "synthetic" or manifest["default_instance_visibility"] != "private":
        raise ValueError("unsupported instance")
    expected = "https://github.com/arceander/Research-OS/blob/" + lock["source_commit"] + "/specification/SPECIFICATION.md"
    if manifest["standard"] != {"version":lock["standard_version"], "source":expected} or manifest["core_version"] != lock["core_version"]:
        raise ValueError("instance version differs from frozen reference")
    for entry in manifest["modules"]:
        if not re.fullmatch(r"[a-z]+", entry["id"]):
            raise ValueError("invalid module ID")
        name = "modules/" + entry["id"] + "/contract.json"
        if entry["version"] != lock["module_profile_version"] or entry["contract_sha256"] != lock["files"].get(name) or digest(checked_file(instance,name)) != lock["files"][name]:
            raise ValueError("module contract differs from frozen reference")
    tool = "module_check.py" if "module_profile" in manifest else "core_check.py"
    # Run only the locally frozen validator; suppress pycache writes.
    result = subprocess.run([sys.executable, "-B", str(checked_file(base,"tools/"+tool)), "validate", str(instance)], check=True, capture_output=True, text=True)
    return json.loads(result.stdout)

def main():
    try:
        result = verify(Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).resolve().parents[1])
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError):
        print("BLOCKED: distribution or synthetic validation failed",file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
