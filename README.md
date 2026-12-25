# Multi-Agent Evaluation Layer

A sanitized, synthetic-data demo of a deterministic evaluation layer for multi-agent systems. Agents (analyst, research, innovation, orchestrator) emit claims; every factual claim must carry source anchors. The evaluator verifies anchors before anything reaches a user.

## What it checks
- **Anchor presence** — a claim with no anchor is blocked.
- **Anchor validity** — anchors must resolve to a known source.
- **Numeric fidelity** — every number in a claim must appear verbatim in an anchored source.
- **Causal language** — words like "caused" or "drove" require an anchor explicitly marked as causal evidence; otherwise the claim is blocked or must be rephrased as association.

Deterministic rules (no model judging a model) make results reproducible, auditable, and regression-testable — the same input always yields the same verdict.

## Run
```bash
python evaluator.py        # demo with synthetic claims
python -m pytest -q        # tests
```

## Files
- `evaluator.py` — claim/source model, anchor checks, demo
- `test_evaluator.py` — pytest suite (supported, unsupported, numeric-mismatch, and causal cases)

## Notes
All data is synthetic. No real organizations, people, or operational figures are included. This is a portfolio demo of an evaluation pattern, not production code.
