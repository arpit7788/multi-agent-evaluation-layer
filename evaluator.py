"""Deterministic anchor-checking evaluation layer (synthetic demo)."""
from dataclasses import dataclass, field
import re

CAUSAL_WORDS = {"caused", "causes", "drove", "driven", "because", "led to", "resulted in"}
NUMBER = re.compile(r"\d[\d,]*\.?\d*%?")

@dataclass(frozen=True)
class Source:
    anchor: str
    text: str
    causal_evidence: bool = False

@dataclass(frozen=True)
class Claim:
    agent: str
    text: str
    anchors: tuple = ()

@dataclass
class Verdict:
    claim: Claim
    passed: bool
    reasons: list = field(default_factory=list)

def evaluate(claim, sources):
    reasons = []
    if not claim.anchors:
        reasons.append("no anchor: unsupported claim")
    resolved = []
    for anchor in claim.anchors:
        if anchor in sources:
            resolved.append(sources[anchor])
        else:
            reasons.append(f"unresolved anchor: {anchor}")
    anchored_text = " ".join(s.text for s in resolved)
    for number in NUMBER.findall(claim.text):
        if number not in anchored_text:
            reasons.append(f"number not in anchored source: {number}")
    lowered = claim.text.lower()
    if any(word in lowered for word in CAUSAL_WORDS):
        if not any(s.causal_evidence for s in resolved):
            reasons.append("causal language without causal evidence")
    return Verdict(claim, passed=not reasons, reasons=reasons)

def evaluate_all(claims, sources):
    return [evaluate(c, sources) for c in claims]

def demo():
    sources = {
        "S1": Source("S1", "Completion rose from 61% to 68% in the synthetic cohort."),
        "S2": Source("S2", "Randomized pilot: reminders caused a 7 point lift.", causal_evidence=True),
    }
    claims = [
        Claim("analyst", "Completion reached 68%.", ("S1",)),
        Claim("research", "Completion reached 90%.", ("S1",)),
        Claim("innovation", "Reminders caused the lift.", ("S1",)),
        Claim("orchestrator", "Reminders caused a 7 point lift.", ("S2",)),
        Claim("analyst", "Everyone improved."),
    ]
    for verdict in evaluate_all(claims, sources):
        status = "PASS" if verdict.passed else "BLOCK"
        print(f"{status} [{verdict.claim.agent}] {verdict.claim.text} {verdict.reasons}")

if __name__ == "__main__":
    demo()
