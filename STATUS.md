# Status — icml26-sg-rot-symmetry-optimal-transport

**Paper:** *Optimal Transport with Symmetry Groups*
**Authors:** Jiechao Zhang, Huichun Zhang, Jian Sun, and Wei Zeng
**Sources:** [OpenReview C4JJrPSwpy](https://openreview.net/forum?id=C4JJrPSwpy) ·
[official implementation](https://github.com/785412985632/SG-ROT-main)

## Release state

The finite, paper-scoped evidence release is documented and repeatable. The
final release gate is `verify_final.py`; it checks the target repository URL,
the single `main` branch, commit attribution, source artifacts, committed
metrics, and the 50-test focused suite.

## Evidence

- Orbit partitions and block algebras are recovered exactly for `Z7`, `D8`,
  `T12`, `O24`, and `I60` from shuffled cost matrices.
- Official reduced LOT and EROT results agree with independent full solvers;
  committed maximum errors are `2.22e-16`, `3.94e-14`, and `2.33e-14` for LOT
  objective, EROT objective, and EROT plan norm respectively.
- Solver-variable reductions are exactly `49x`, `64x`, `144x`, `576x`, and
  `3600x` for the five families.
- Three symmetry-breaking controls detect point, cost, and marginal violations.
- The claim-3 audit verifies its local artifacts by SHA-256 and classifies the
  literal broad priority wording as `falsified_literal_claim` because of
  Takeda et al.'s earlier cyclic-symmetry OT work. It does not establish or
  disprove the narrower arbitrary-finite-group novelty claim.

## Explicit limits

- Finite numerical checks do not independently prove the paper's universal
  orbit-recovery, optimum-preservation, or complexity theorems.
- The release tests the five implemented group families and small exact
  instances; it does not reproduce every scale, figure, or application result.
- External image/molecular data and large GPU experiments are
  `NOT_REPRODUCED`.
- Prior-art classification is limited to the curated, artifact-pinned registry
  in [`repro/data/claim3_prior_art.json`](repro/data/claim3_prior_art.json).

## Provenance

The official source snapshot is recorded as
`785412985632/SG-ROT-main@8065b3962a2ab3449b39667f1a437914be989eb7` in the
source manifest. Independent paths and evidence boundaries are in
[`CLAIM_EVIDENCE.md`](CLAIM_EVIDENCE.md) and [`docs/SOURCE_AUDIT.md`](docs/SOURCE_AUDIT.md).
