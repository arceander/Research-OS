# SPDX-License-Identifier: Apache-2.0
"""Verify a synthetic instance from a trusted copy of this versioned verifier.
No authorization, signature, authenticity of the verifier itself or scientific claims.
Use `python -I -B <trusted verifier> <instance>` for an untrusted instance.
"""
from pathlib import Path, PurePosixPath
import hashlib
import json
import re
import subprocess
import sys
import tempfile

SOURCE_COMMIT = "f9b3861e88ffa65d73cd7fdfea753d2d90b04c03"
TEMPLATE_VERSION = "0.1.0-draft.2"
LOCK_FINGERPRINT = "330ac62a8545029a6188341aabd73e41e4982c29239847768567a91a0d91165b"


def load(path):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("duplicate key")
            result[key] = value
        return result
    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=pairs,
                      parse_constant=lambda _: (_ for _ in ()).throw(ValueError("invalid JSON constant")))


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


def lock_fingerprint(lock):
    # Avoid a recursive dependency: the only excluded value is the verifier's
    # own hash. verify_files compares that value with this trusted script.
    normalized = dict(lock)
    normalized["template_files"] = dict(lock["template_files"])
    del normalized["template_files"]["template/verify.py"]
    return hashlib.sha256(json.dumps(normalized, ensure_ascii=False, sort_keys=True,
                        separators=(",", ":"), allow_nan=False).encode("utf-8")).hexdigest()


def verify_files(root, lock):
    if (lock["template_version"] != TEMPLATE_VERSION or lock["standard_version"] != "0.1.0"
            or lock["source_commit"] != SOURCE_COMMIT or lock_fingerprint(lock) != LOCK_FINGERPRINT):
        raise ValueError("unsupported or untrusted distribution inventory")
    if lock["template_files"]["template/verify.py"] != digest(Path(__file__)):
        raise ValueError("verifier differs from trusted version")
    for name, expected in lock["files"].items():
        if digest(checked_file(root, name)) != expected:
            raise ValueError("frozen reference digest mismatch")


def verify_bundle_inventory(base, lock):
    expected = set(lock["files"]) | {"verify.py", "distribution.json"}
    actual = set()
    for item in base.rglob("*"):
        if item.is_symlink():
            raise ValueError("symbolic link in reference bundle")
        if item.is_file():
            actual.add(item.relative_to(base).as_posix())
        elif not item.is_dir():
            raise ValueError("unexpected reference entry")
    if actual != expected:
        raise ValueError("unexpected or missing frozen reference file")


# Isolated process: never append the submitted instance's directories to
# sys.path. Load the known core file explicitly from a checked private copy;
# module_check's fallback import resolves the preloaded core only.
_BOOTSTRAP = """import importlib.util, runpy, sys
from pathlib import Path
root, tool, instance = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
source = root / 'tools' / 'core_check.py'
spec = importlib.util.spec_from_file_location('core_check', source)
core = importlib.util.module_from_spec(spec)
sys.modules['core_check'] = core
spec.loader.exec_module(core)
sys.argv = [str(root / 'tools' / tool), 'validate', instance]
runpy.run_path(sys.argv[0], run_name='__main__')
"""


def checked_validation_copy(base, lock, tool, instance):
    names = {"tools/core_check.py", "core/core.schema.json"}
    if tool == "module_check.py":
        names |= {"tools/module_check.py", "modules/module.schema.json"}
    with tempfile.TemporaryDirectory(prefix="research-os-verification-") as temp:
        root = Path(temp)
        for name in sorted(names):
            # Hash the actual bytes copied rather than trusting an earlier check.
            payload = checked_file(base, name).read_bytes()
            if hashlib.sha256(payload).hexdigest() != lock["files"][name]:
                raise ValueError("reference changed during validation preparation")
            target = root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(payload)
        result = subprocess.run([sys.executable, "-I", "-B", "-c", _BOOTSTRAP,
                                 str(root), tool, str(instance)], cwd=root, check=True,
                                capture_output=True, text=True, timeout=90)
    value = json.loads(result.stdout)
    if not isinstance(value, dict) or value.get("result") != "pass":
        raise ValueError("validator did not return success")
    return value


def verify(instance, *, constructing=False):
    instance = Path(instance).resolve(strict=True)
    if (instance / ".incomplete").exists() and not constructing:
        raise ValueError("incomplete instance")
    base = instance / "_research_os"
    if base.is_symlink():
        raise ValueError("symbolic reference root")
    lock = load(checked_file(base, "distribution.json"))
    verify_files(base, lock)
    verify_bundle_inventory(base, lock)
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
    return checked_validation_copy(base, lock, tool, instance)


def main():
    try:
        result = verify(Path(sys.argv[1]) if len(sys.argv)==2 else Path(__file__).resolve().parents[1])
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError):
        print("BLOCKED: distribution or synthetic validation failed",file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
