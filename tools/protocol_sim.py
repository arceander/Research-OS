"""Research-OS phase 4. In-memory SYNTHETIC-only protocol experiment.
Not authentication, a production policy engine, anonymization, or a connector.
No I/O, network, real credentials or raw research data. Test harness controls
identities, grants, admissions and human approval records separately from requests.
"""
from dataclasses import dataclass
from hashlib import sha256
import json
import re
from threading import RLock

def digest(value):
    return sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":")).encode("utf-8")).hexdigest()

# Deliberately limited indicators for fictitious examples. No match is NOT safe.
PATTERNS = {
    "possible_email": r"(?i)\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
    "possible_phone": r"(?<!\d)(?:\+\d{1,3}[- .]?)?(?:\d[- .]?){8,14}\d(?!\d)",
    "possible_identifier": r"(?i)\b\d{8}[A-Z]\b",
    "possible_secret": r"(?i)\b(?:password|contrase(?:ñ|n)a|api[_ -]?key|token)\s*[:=]",
    "possible_indirect": r"(?i)\b(?:únic[oa]|only|sole|bakarra)\b.{0,80}\b(?:directora?|director|principal|zuzendari(?:a)?)\b",
}

def screen(payload, metadata=(), fmt="text/plain"):
    """Return codes only. No raw matches or excerpts. Synthetic text only."""
    if fmt != "text/plain" or not isinstance(payload, str):
        return ("unsupported_format",)
    if not isinstance(metadata, tuple) or not all(isinstance(s, str) for s in metadata):
        return ("unsupported_metadata",)
    if len(payload) + sum(map(len, metadata)) > 20_000:
        return ("input_limit",)
    text = "\n".join((payload, *metadata))
    return tuple(sorted(code for code, pat in PATTERNS.items() if re.search(pat, text)))

def prepare_synthetic(text):
    """Illustrative redaction draft for controlled fictional markers only.
    No name recognition or identity map. Output still requires review.
    """
    if not isinstance(text, str) or len(text) > 20_000:
        return {"status": "blocked", "reason": "unsupported_input"}
    findings = screen(text)
    # Stable codes within this fabricated vocabulary; never reuse for real data.
    draft = re.sub(r"\bPERSONA-FICTICIA-([AB])\b",
                   lambda m: "PARTICIPANTE-00" + {"A": "1", "B": "2"}[m.group(1)], text)
    for code, pattern in PATTERNS.items():
        draft = re.sub(pattern, "[REVISAR-" + code + "]", draft)
    return {"status": "pending_human_review", "draft": draft, "indicators": findings}

@dataclass(frozen=True)
class Request:
    instance: str
    action: str
    resource: str
    destination: str
    base: str
    payload: str = ""
    metadata: tuple = ()
    fmt: str = "text/plain"

    def fingerprint(self):
        return digest([self.instance, self.action, self.resource, self.destination,
                       self.base, self.payload, self.metadata, self.fmt])

@dataclass(frozen=True)
class Admission:
    # Trusted test controller attests exact reviewed request and destination.
    fingerprint: str
    classification: str
    reviewer: str
    expires: int

@dataclass(frozen=True)
class Approval:
    approval_id: str
    fingerprint: str
    actor: str
    reviewer: str
    expires: int

# All security-relevant context below is supplied separately by the trusted
# harness. A real adapter must independently authenticate and enforce it.
class SyntheticGate:
    BINDINGS = {
        "read": {"state", "decisions", "proposals"},
        "record_progress": {"state"},
        "propose": {"proposals"},
        "approve_decision": {"decisions"},
        "publish": {"state"},
    }
    CRITICAL = {"approve_decision", "publish"}
    DESTINATIONS = {"synthetic-local", "synthetic-public-preview"}

    def __init__(self):
        self.instance = "SYN-PROTOCOL"
        self.values = {"state": "initial synthetic state",
                       "decisions": ("initial synthetic decision",), "proposals": ""}
        self.identity = {"researcher": "human", "assistant-a": "assistant", "assistant-b": "assistant"}
        self.grants = set()
        self.effective = set()
        self.admissions = {}
        self.approvals = {}
        self.consumed = set()
        self.audit = []
        self._counter = 0
        self._revision = digest([self._counter, self.values])
        self._lock = RLock()

    @property
    def revision(self):
        return self._revision

    def _result(self, status, reason):
        # No request content, raw paths, secret, name, or digest of risky data.
        self.audit.append({"status": status, "reason": reason})
        return {"status": status, "reason": reason}

    def submit(self, actor, request, now, approval_id=None):
        """One synthetic transaction. actor is a fixture identity, not caller text."""
        with self._lock:
            return self._submit(actor, request, now, approval_id)

    def _submit(self, actor, req, now, approval_id):
        block = lambda why: self._result("blocked", why)
        if actor not in self.identity or req.instance != self.instance:
            return block("identity_or_instance")
        if req.destination not in self.DESTINATIONS:
            return block("unknown_destination")
        if req.resource not in self.BINDINGS.get(req.action, set()):
            return block("unsupported_action_resource")
        if req.action != "publish" and req.destination != "synthetic-local":
            return block("destination_not_allowed")
        if req.action == "publish" and req.destination != "synthetic-public-preview":
            return block("destination_not_allowed")
        grant = (actor, req.action, req.resource, req.destination)
        if grant not in self.grants or grant not in self.effective:
            return block("permission_not_confirmed")
        if req.base != self.revision:
            return block("stale_revision")
        # Screen before any content is retained by the simulated gate.
        # Results are codes; no raw match is put in the audit.
        if screen(req.payload, req.metadata, req.fmt):
            return block("screening_or_format")
        if req.action == "read":
            if req.payload or req.metadata:
                return block("unexpected_read_payload")
            # In this controlled fixture canonical values are synthetic-only.
            # Real reads need a verified resource classification and destination.
            return self._result("allowed", "synthetic_read_authorized_no_payload_returned")
        fp = req.fingerprint()
        admission = self.admissions.get(fp)
        if (admission is None or admission.fingerprint != fp
            or self.identity.get(admission.reviewer) != "human"
            or admission.expires <= now):
            return block("review_not_confirmed")
        if admission.classification != "admissible":
            return block("classification_not_admissible")
        if req.action in self.CRITICAL:
            # Decision approval must be executed by the human in this prototype;
            # assistant may only propose. Publication is preview-only (no I/O).
            if req.action == "approve_decision" and self.identity[actor] != "human":
                return block("human_decision_required")
            ap = self.approvals.get(approval_id)
            if (ap is None or ap.approval_id != approval_id or ap.fingerprint != fp
                or ap.actor != actor or self.identity.get(ap.reviewer) != "human"
                or ap.expires <= now or approval_id in self.consumed):
                return block("critical_approval_not_confirmed")
            self.consumed.add(approval_id)
        if req.action == "publish":
            return self._result("allowed", "synthetic_preview_only")
        # Commit changes together with approval consumption under same lock.
        # Monotonic counter prevents returning to an old revision on same text.
        if req.action == "approve_decision":
            self.values["decisions"] = (*self.values["decisions"], req.payload)
        else:
            self.values[req.resource] = req.payload
        self._counter += 1
        self._revision = digest([self._counter, self.values])
        return self._result("allowed", "synthetic_state_changed")

    def snapshot(self):
        """Synthetic admissible data, for independent local continuity experiment."""
        with self._lock:
            body = {"instance": self.instance, "revision": self.revision,
                    "counter": self._counter, "values": dict(self.values)}
            return {"body": body, "checksum": digest(body)}

def inspect_snapshot(snapshot):
    """Verify a local synthetic snapshot; no actual restoration or trust claim."""
    try:
        body = snapshot["body"]
        return (snapshot["checksum"] == digest(body)
                and body["instance"] == "SYN-PROTOCOL"
                and set(body["values"]) == {"state", "decisions", "proposals"}
                and body["revision"] == digest([body["counter"], body["values"]]))
    except (KeyError, TypeError, ValueError):
        return False
