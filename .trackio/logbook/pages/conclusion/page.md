# Conclusion


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_3d14562013bc", "created_at": "2026-07-17T04:23:31+00:00", "title": "Executive summary", "pinned": true, "pinned_at": "2026-07-17T04:23:31+00:00"}
-->
Claims 1 and 2 are verified across every supported finite-group family. Claim 3 — the priority claim that the method is "the first to systematically incorporate finite group symmetries into optimal transport" — is **falsified in its literal wording** by primary-source prior art: *Optimal Transport with Cyclic Symmetry* (Takeda, Akagi, Marumo, Niwa; arXiv 2023-11-22, AAAI 2024) gives systematic LOT and EROT algorithms exploiting cyclic-group symmetry (a finite group), reducing problem size while preserving the original optimum. The audit is deterministic, artifact-verified (SHA-256 pinned PDF and verdict snapshot), and executed on the Claim 3 page with captured output; 30/30 dedicated audit tests pass. SG-ROT's narrower arbitrary-finite-group and automatic-orbit-recovery contribution is not disputed by this falsification.

## Scope & cost

| | This reproduction | Full replication |
|---|---|---|
| Scope | Complete exact OT instances for all 5 group families + primary-source priority audit | Adds large hardware timing and image/molecule experiments |
| Hardware | CPU | CUDA GPU for released random-order scale |
| Time | Under 3 seconds | Large timing suite is longer |
| Cost | $0 | GPU compute |
| Outcome | Claims 1–2 verified: orbit recovery, optimality, exact complexity reduction. Claim 3 literal priority wording falsified via pre-2026 cyclic-symmetry OT prior art | Adds application benchmarks |
