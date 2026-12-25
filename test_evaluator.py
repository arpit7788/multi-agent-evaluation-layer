from evaluator import Claim, Source, evaluate

SOURCES = {
    "S1": Source("S1", "Completion rose from 61% to 68%."),
    "S2": Source("S2", "Pilot: reminders caused a 7 point lift.", causal_evidence=True),
}

def test_supported_claim_passes():
    assert evaluate(Claim("analyst", "Completion reached 68%.", ("S1",)), SOURCES).passed

def test_no_anchor_blocked():
    verdict = evaluate(Claim("analyst", "Everyone improved."), SOURCES)
    assert not verdict.passed

def test_unresolved_anchor_blocked():
    assert not evaluate(Claim("research", "Completion reached 68%.", ("S9",)), SOURCES).passed

def test_number_mismatch_blocked():
    assert not evaluate(Claim("research", "Completion reached 90%.", ("S1",)), SOURCES).passed

def test_causal_without_evidence_blocked():
    assert not evaluate(Claim("innovation", "Reminders caused the lift.", ("S1",)), SOURCES).passed

def test_causal_with_evidence_passes():
    assert evaluate(Claim("orchestrator", "Reminders caused a 7 point lift.", ("S2",)), SOURCES).passed
