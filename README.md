# icml26-sg-rot-symmetry-optimal-transport

Independent evidence audit and finite reproduction for **Optimal Transport with
Symmetry Groups** (SG-ROT), an ICML 2026 paper.

## Paper

- **Authors:** Jiechao Zhang, Huichun Zhang, Jian Sun, and Wei Zeng
- **Primary record:** [OpenReview C4JJrPSwpy](https://openreview.net/forum?id=C4JJrPSwpy)
- **Published:** 30 April 2026; ICML 2026
- **Official implementation:** [`785412985632/SG-ROT-main`](https://github.com/785412985632/SG-ROT-main)
- **Canonical audit repository:** <https://github.com/MachineLearning-Nerd/icml26-sg-rot-symmetry-optimal-transport>

The paper proposes recovering finite-group orbit structure directly from an
optimal-transport cost matrix, then solving reduced linear OT (LOT) and
entropy-regularized OT (EROT) problems while preserving the original optimum.
Its experiments cover cyclic, dihedral, tetrahedral, octahedral, and
icosahedral symmetry families, as well as larger application settings.

## Reproduction status

Statuses describe the evidence actually produced in this repository. Finite
checks support the stated scope; they do not replace the paper's general proofs
or establish a new priority claim.

| Paper result or claim | Status | Evidence boundary |
|---|---|---|
| Orbit decomposition and block-algebra recovery | `SUPPORTED_FINITE_EXACT` | Five group families (`Z`, `D`, `T`, `O`, `I`) are generated, shuffled, recovered from cost-matrix signatures, and checked against the hidden partitions. |
| Reduced LOT and EROT preserve the tested optimum | `SUPPORTED_FINITE_INDEPENDENT_SOLVER` | Official reduced solvers are compared with independent full LP and full Sinkhorn solvers; maximum committed errors are `2.22e-16` for LOT, `3.94e-14` for EROT objective, and `2.33e-14` for EROT plan Frobenius error. |
| Algorithmic coverage of the five implemented finite-group families | `SUPPORTED_FINITE_ALGORITHMIC` | The committed producer covers `Z7`, `D8`, `T12`, `O24`, and `I60`, including non-abelian families; this is finite implementation evidence, not a universal theorem check. |
| Literal “first to systematically incorporate finite group symmetries” priority claim | `REFUTED_AS_STATED` | The deterministic audit finds the qualifying pre-2026 paper *Optimal Transport with Cyclic Symmetry* (Takeda et al., [arXiv:2311.13147](https://arxiv.org/abs/2311.13147)). The narrower arbitrary-finite-group and automatic-orbit-recovery contribution is not evaluated for novelty here. |
| Large application experiments, figures, and external data | `NOT_REPRODUCED` | This release does not claim to regenerate the paper's image/molecular or other large-scale experiments. |

## How each claim is produced

| Evidence target | Producer path | Independent check | Stored result |
|---|---|---|---|
| Orbit recovery | `repro/src/run_sgrot.py:transformations`, `make_instance`, and `recover_orbits` | Exact partition comparison against the hidden group-element labels after a common random shuffle | `outputs/summary.json` → `groups[*].orbit_recovery` |
| Block algebra/permutation recovery | `repro/src/run_sgrot.py:permutation_matrix` | Every recovered block row is checked to be a permutation of all group elements | `outputs/summary.json` → `claim_1` and `groups[*].orbit_recovery` |
| LOT optimum preservation | `run_group` → official `compute_OR_SG_LOT` | Independent sparse SciPy/HiGHS LP over every full coupling variable | `outputs/summary.json` → `claim_2` and `groups[*].lot` |
| EROT optimum and plan preservation | `run_group` → official `compute_OR_SG_EROT` | Independent full-matrix Sinkhorn iteration, including objective, marginals, and plan norm | `outputs/summary.json` → `claim_2` and `groups[*].erot` |
| Symmetry assumptions | `controls` | Point perturbation, random cost, and non-invariant marginal controls must be rejected or detected | `outputs/summary.json` → `negative_controls` |
| Priority wording | `repro/src/audit_claim3_priority.py` | Criteria evaluation over a pinned registry with SHA-256-verified verdict and prior-paper artifacts | `outputs/claim3_prior_art.json` and [`docs/CLAIM3_PRIOR_ART_AUDIT.md`](docs/CLAIM3_PRIOR_ART_AUDIT.md) |

The full-vs-reduced solver comparison intentionally uses the official
block-ordered solver protocol after the separate random-order recovery check.
This makes the two evidence paths explicit rather than silently conflating
orbit identification with solver execution.

## Repository map

- [`official/`](official/) — vendored official implementation snapshot. The
  source is retained for provenance and called through its reduced LOT/EROT
  functions; it is not silently rewritten.
- [`repro/src/run_sgrot.py`](repro/src/run_sgrot.py) — independent finite
  instance generator, orbit/algebra audit, full-solver baselines, and controls.
- [`repro/src/audit_claim3_priority.py`](repro/src/audit_claim3_priority.py) —
  fail-closed prior-art criteria evaluator.
- [`repro/tests/`](repro/tests/) — 50 focused tests covering numerical paths,
  controls, provenance validation, and tamper cases.
- [`outputs/`](outputs/) and [`repro/evidence/`](repro/evidence/) — committed
  aggregate results and provenance artifacts.
- [`CLAIM_EVIDENCE.md`](CLAIM_EVIDENCE.md),
  [`SOURCE_MANIFEST.md`](SOURCE_MANIFEST.md), and [`BRANCH_AUDIT.md`](BRANCH_AUDIT.md)
  — detailed release records.

The release branch is deliberately just `main`; there are no claim-specific,
`orx`, `master`, or session branches.

## Reproduce the finite audit

Python 3.12 is required by the pinned dependency set.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

python repro/src/run_sgrot.py --output outputs/summary.json
python repro/src/audit_claim3_priority.py
python -m pytest -q

# Release gate: documentation, metrics, artifacts, refs, and tests.
python verify_final.py
```

Floating-point solver values and timings can vary slightly across compatible
BLAS/SciPy builds. The tests and release verifier therefore check numerical
tolerances and exact discrete coverage, rather than requiring byte-identical
rerun JSON.

## Citation and thanks

Please cite the original paper and this independent audit when using the code:

```bibtex
@inproceedings{zhang2026optimal,
  title     = {Optimal Transport with Symmetry Groups},
  author    = {Zhang, Jiechao and Zhang, Huichun and Sun, Jian and Zeng, Wei},
  booktitle = {International Conference on Machine Learning},
  year      = {2026},
  url       = {https://openreview.net/forum?id=C4JJrPSwpy}
}
```

Thank you to Jiechao Zhang, Huichun Zhang, Jian Sun, and Wei Zeng for making
the SG-ROT implementation available and for presenting a clear route from
symmetry structure to reduced OT solvers. Their release made this independent
finite audit possible. This repository is an independent reproduction and is
not author-endorsed.

All publication commits in this repository are attributed to
`MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>`.
