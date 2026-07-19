# Claim 3 — Priority claim audit


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_782645aeccf0", "created_at": "2026-07-17T04:23:23+00:00", "title": "Primary-source audit contradicts the literal finite-group OT priority claim"}
-->
**Challenge claim:** “Method is the first to systematically incorporate finite group symmetries into optimal transport.”

## Result

Primary-source evidence contradicts the literal “first” assertion. Takeda, Akagi, Marumo, and Niwa first posted *Optimal Transport with Cyclic Symmetry* on 2023-11-22 and published it at AAAI 2024, before the 2026 SG-ROT paper. Their paper gives systematic algorithms for linear OT and entropy-regularized OT that exploit cyclic symmetry, reduce the optimization to fewer variables, and recover the original optimal solution and objective value.

A cyclic group is a finite group. Therefore this prior work predates and contradicts the literal broad challenge claim.

## Scope boundary

This result does **not** dispute SG-ROT's narrower contribution: extending symmetry reduction beyond cyclic groups to arbitrary finite groups, including non-abelian families, and recovering orbit structure directly from the cost matrix without prior group knowledge.

## Reproducible evidence

- [Machine-readable audit](https://github.com/MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport/blob/843342cee19532961ec7f688ba00d52b086fb4e8/outputs/claim3_prior_art.json)
- [Full source audit](https://github.com/MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport/blob/843342cee19532961ec7f688ba00d52b086fb4e8/docs/CLAIM3_PRIOR_ART_AUDIT.md)
- [Archived primary source](https://github.com/MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport/blob/843342cee19532961ec7f688ba00d52b086fb4e8/repro/evidence/claim3/2311.13147v1.pdf)
- [SHA-256 manifest](https://github.com/MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport/blob/843342cee19532961ec7f688ba00d52b086fb4e8/repro/evidence/claim3/SHA256SUMS)
- Rerun: `python repro/src/audit_claim3_priority.py` ([source](https://github.com/MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport/blob/843342cee19532961ec7f688ba00d52b086fb4e8/repro/src/audit_claim3_priority.py))

Primary sources:

- https://arxiv.org/abs/2311.13147
- https://ojs.aaai.org/index.php/AAAI/article/view/29444
- https://openreview.net/forum?id=C4JJrPSwpy

**Local assessment:** the literal challenge claim is falsified; the narrower arbitrary-finite-group novelty remains intact. The public judge determines the official verdict.
