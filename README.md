# Repro — Optimal Transport with Symmetry Groups (ICML 2026)

Complete-problem reproduction of SG-ROT ([OpenReview `C4JJrPSwpy`](https://openreview.net/forum?id=C4JJrPSwpy)).

All five supported finite-group families are tested: cyclic `Z`, dihedral `D`,
tetrahedral `T`, octahedral `O`, and icosahedral `I`. From randomly shuffled cost
matrices alone, all source and target orbit partitions are recovered exactly.
The official reduced solvers then match independent full linear OT objectives to
`2.22e-16`, entropy-regularized objectives to `3.94e-14`, and unique EROT plans
to `2.33e-14` Frobenius error. Solver-variable reductions range from 49× to
3,600×. Three symmetry-assumption controls are rejected.

```bash
uv venv --python 3.12
source .venv/bin/activate
uv pip install -r requirements.txt
python repro/src/run_sgrot.py --output outputs/summary.json
pytest -q
```

Official code pinned at `8065b3962a2ab3449b39667f1a437914be989eb7`.

### Claim 3 prior-art audit

```bash
python repro/src/audit_claim3_priority.py
pytest -q repro/tests/test_claim3_priority.py
```

The deterministic criteria evaluator checks a curated primary-source registry
against cryptographically verified PDF and official-verdict artifacts. It finds
qualifying pre-2026 prior work for the literal challenge-provided priority claim.
The cyclic prior work does not evaluate or refute SG-ROT's narrower
arbitrary-finite-group and automatic-orbit-recovery contribution.
