# SPDX-License-Identifier: Apache-2.0
"""Local synthetic-only interview and explicit review over the approved Template."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata

from template_pack import IDS, ROOT, create, digest, load

VERSION = "0.1.0-draft.1"
APPROACHES = ("core", "quantitative", "qualitative", "mixed", "other", "undecided")
NEEDS = ("literature", "design", "publication")
CAPABILITIES = ("consultative", "documentary", "scientific", "operational", "proactive")
ANSWERS = {"classification", "instance_id", "approach", "integration", "needs",
           "modules", "requested_capabilities"}


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def fingerprint(value):
    return hashlib.sha256(canonical(value).encode("utf-8")).hexdigest()


def choices(values, allowed):
    if (type(values) is not list or any(type(v) is not str or v not in allowed for v in values)
            or len(values) != len(set(values))):
        raise ValueError("invalid choices")
    return [v for v in allowed if v in values]


def recommendations(approach, integration, needs):
    if approach not in APPROACHES or type(integration) is not bool:
        raise ValueError("invalid approach")
    if integration and approach != "mixed":
        raise ValueError("integration only queried for mixed")
    selected = set(choices(needs, NEEDS))
    if approach in ("quantitative", "mixed"):
        selected.add("quantitative")
    if approach in ("qualitative", "mixed"):
        selected.add("qualitative")
    if integration:
        selected.add("mixed")
    return [slug for slug in IDS if slug in selected]


def proposal(answers):
    # Only controlled categorical values and a non-identifying synthetic ID.
    # No narratives, filenames, URLs, credentials, data or purported permissions.
    if type(answers) is not dict or set(answers) != ANSWERS:
        raise ValueError("invalid answer fields")
    if answers["classification"] != "synthetic-only":
        raise ValueError("classification not admitted")
    ident = answers["instance_id"]
    if type(ident) is not str or not re.fullmatch(r"SYN-[A-Z0-9-]{1,76}", ident):
        raise ValueError("synthetic ID required")
    if type(answers["approach"]) is not str:
        raise ValueError("invalid approach")
    needs = choices(answers["needs"], NEEDS)
    recommended = recommendations(answers["approach"], answers["integration"], needs)
    selected = choices(answers["modules"], IDS)
    if "mixed" in selected and not {"quantitative", "qualitative"} <= set(selected):
        raise ValueError("explicit mixed dependencies required")
    capabilities = choices(answers["requested_capabilities"], CAPABILITIES)
    clean = dict(answers, needs=needs, modules=selected, requested_capabilities=capabilities)
    lock_path = ROOT / "template/source-lock.json"
    lock = load(lock_path)
    return {
        "initializer_version": VERSION,
        "answers": clean,
        "recommendations": recommended,
        "not_selected": [v for v in recommended if v not in selected],
        "selected_additional": [v for v in selected if v not in recommended],
        "distribution": {key: lock[key] for key in ("standard_version", "template_version",
                         "core_version", "module_profile_version", "source_commit")},
        "distribution_sha256": digest(lock_path),
        "governance": {"destination": "new-local-folder-only", "classification": "public-admissible-synthetic-only",
                       "permissions": [], "effective_access": "not-verified-not-granted",
                       "authority": "human-review-synthetic-simulation",
                       "retention": "synthetic-local-test-only",
                       "remote_operations": False},
    }


def validate(plan):
    if type(plan) is not dict or type(plan.get("answers")) is not dict:
        raise ValueError("invalid proposed configuration")
    expected = proposal(plan["answers"])
    if canonical(plan) != canonical(expected):
        raise ValueError("configuration differs from current candidate; review again")
    return expected


def target_path(destination):
    path = Path(destination)
    if path.exists() or path.is_symlink() or path.name in ("", ".", ".."):
        raise ValueError("destination already exists or is invalid")
    return path.parent.resolve(strict=True) / path.name


def review(plan, destination):
    checked = validate(plan)
    target = target_path(destination)
    # This digest binds a local synthetic confirmation, not authentication.
    return {"configuration": checked, "destination": str(target),
            "confirmation": "CONFIRMO " + fingerprint({"configuration": checked, "destination": str(target)})}


def generate(plan, destination, confirmation):
    current = review(plan, destination)
    if confirmation != current["confirmation"]:
        raise ValueError("exact explicit confirmation required")
    answers = current["configuration"]["answers"]
    # No mutation of the reviewed plan or of pre-existing instances.
    return create(Path(current["destination"]), answers["instance_id"], answers["modules"])


def select(prompt, options, ask):
    value = unicodedata.normalize("NFC", ask(prompt)).strip().lower()
    if value not in options:
        raise ValueError("unknown answer; no interpretation")
    return options[value]


def list_answer(prompt, allowed, ask):
    raw = ask(prompt).strip().lower()
    if raw == "ninguno":
        return []
    return choices([v.strip() for v in raw.split(",")], allowed)


def interview(ask=input, tell=print):
    classification = select(
        "¿Solo material inventado para una prueba? (solo ficticio / real / incierto): ",
        {"solo ficticio":"synthetic-only", "real":"blocked", "incierto":"blocked"}, ask)
    if classification != "synthetic-only":
        raise ValueError("stop before collecting further information")
    ident = ask("ID de prueba (ej. SYN-ALPHA; no nombres reales): ").strip()
    if not re.fullmatch(r"SYN-[A-Z0-9-]{1,76}", ident):
        raise ValueError("synthetic ID required")
    approach = select("¿Qué enfoque quieres simular? (solo core / cuantitativo / cualitativo / mixto / otro / por decidir): ",
                      {"solo core":"core", "cuantitativo":"quantitative", "cualitativo":"qualitative",
                       "mixto":"mixed", "otro":"other", "por decidir":"undecided"}, ask)
    integration = False
    if approach == "mixed":
        integration = select("¿Quieres simular integración de ambos resultados? (sí / no): ", {"sí":True, "si":True, "no":False}, ask)
    needs = list_answer("¿Qué otras funciones necesitas? (literature, design, publication; separadas por coma, o ninguno): ", NEEDS, ask)
    recommended = recommendations(approach, integration, needs)
    tell("Recomendación, no selección: " + (", ".join(recommended) or "ninguno"))
    tell("Mixed requiere seleccionar también quantitative y qualitative.")
    selected = list_answer("Elige explícitamente módulos (literature, design, quantitative, qualitative, mixed, publication; o ninguno): ", IDS, ask)
    capabilities = list_answer("¿Qué capacidades de IA te interesan SOLO como intención? (consultative, documentary, scientific, operational, proactive; o ninguno): ", CAPABILITIES, ask)
    return proposal({"classification":classification, "instance_id":ident, "approach":approach,
                     "integration":integration, "needs":needs, "modules":selected,
                     "requested_capabilities":capabilities})


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action", required=True)
    interview_cmd = commands.add_parser("interview")
    interview_cmd.add_argument("--out", type=Path, required=True)
    generate_cmd = commands.add_parser("generate")
    generate_cmd.add_argument("plan", type=Path)
    generate_cmd.add_argument("destination", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.action == "interview":
            plan = interview()
            print(json.dumps(plan, ensure_ascii=False, indent=2))
            with args.out.open("x", encoding="utf-8", newline="\n") as file:
                file.write(json.dumps(plan, ensure_ascii=False, indent=2) + "\n")
            print("Borrador local; no es aprobación ni instancia.")
        else:
            plan = load(args.plan)
            current = review(plan, args.destination)
            print(json.dumps(current, ensure_ascii=False, indent=2))
            confirmation = input("Si has revisado TODO y autorizas esta prueba, escribe la confirmación exacta; si no, cancela: ")
            result = generate(plan, args.destination, confirmation)
            print(json.dumps({"result":result, "review_sha256":confirmation.split()[1],
                              "approval_kind":"synthetic-local-confirmation-only"}, ensure_ascii=False, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError, EOFError, KeyboardInterrupt, subprocess.CalledProcessError):
        print("BLOCKED: no se pudo completar; no reutilices una salida incompleta ni compartas entradas prohibidas.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
