# Source and scope audit

## Paper and official source

The primary paper record is [OpenReview C4JJrPSwpy](https://openreview.net/forum?id=C4JJrPSwpy),
which identifies *Optimal Transport with Symmetry Groups* by Jiechao Zhang,
Huichun Zhang, Jian Sun, and Wei Zeng as an ICML 2026 paper. The official code
link in that record is
[`785412985632/SG-ROT-main`](https://github.com/785412985632/SG-ROT-main).
This repository vendors the official implementation snapshot identified in the
manifest as commit `8065b3962a2ab3449b39667f1a437914be989eb7`.

The official implementation contains separate random-order and block-order
protocols. This audit preserves that distinction: it first recovers hidden row
and column orbits from a shuffled cost matrix, then evaluates the reduced
solvers on the corresponding complete block-ordered instance.

## Independent solver checks

The audit does not treat the official reduced solver as its only oracle.

- LOT is solved independently as a sparse SciPy/HiGHS linear program over every
  full coupling variable.
- EROT is solved independently by full-matrix Sinkhorn iteration.
- Reconstructed plans are checked for both row and column marginals.
- EROT plans are compared by Frobenius norm in addition to objective values.
- Variable counts are checked directly: the full problem has `(m|G|)^2`
  variables and the reduced problem has `m^2`, giving an exact `|G|^2` factor
  for these instances.

These checks support the finite evidence status in the README. They do not
replace the paper's proofs or demonstrate asymptotic runtime on the largest
reported configurations.

## Claim 1 — orbit and algebra recovery

`repro/src/run_sgrot.py` constructs symmetric point sets through the official
transformation generator, creates a common random permutation, and recovers
partitions from sorted cost signatures. `exact_partition_match` compares the
recovered equivalence relation with hidden group-element labels. The block
permutation matrix is then checked row by row against all group elements.

The committed result covers `Z7`, `D8`, `T12`, `O24`, and `I60`, with three base
orbits in each case. The negative controls deliberately break point symmetry,
replace the cost by random values, and perturb an invariant marginal.

## Claim 2 — reduced LOT and EROT

`run_group` imports the official `compute_OR_SG_LOT` and
`compute_OR_SG_EROT` paths, reconstructs the full plans, and compares them with
the independent full solvers. The committed aggregate reports maximum absolute
LOT objective error `2.220446049250313e-16`, EROT objective error
`3.930189507173054e-14`, and EROT plan error
`2.323188247580494e-14`. These are floating-point checks, so the release gate
uses the test thresholds rather than exact decimal equality.

## Claim 3 — coverage versus priority

The finite producer supports the algorithmic coverage claim for the five group
families and explicitly includes non-abelian `D`, `T`, `O`, and `I` cases. That
finite coverage is separate from the paper's broad priority wording.

The local prior-art evaluator records the challenge wording “Method is the
first to systematically incorporate finite group symmetries into optimal
transport.” It verifies the archived verdict snapshot and the prior-paper PDF
(`repro/evidence/claim3/2311.13147v1.pdf`) by SHA-256, then applies five
explicit criteria. *Optimal Transport with Cyclic
Symmetry* by Takeda et al. ([arXiv:2311.13147](https://arxiv.org/abs/2311.13147);
[AAAI record](https://ojs.aaai.org/index.php/AAAI/article/view/29444)) predates
the claim paper and qualifies under that literal test. Because a cyclic group
is finite, the broad priority wording is classified as refuted as stated.

The audit does not evaluate the narrower contribution—arbitrary finite groups
with automatic orbit recovery—so it neither establishes nor refutes that
narrower novelty claim.

## Not reproduced

This release does not claim to regenerate the official image, molecular, or
other large-scale application experiments; their external data, GPU environment,
figures, and scale-dependent timing results are not included in the release
gate. Vendored official files are provenance artifacts, not independent
reproduction results.
