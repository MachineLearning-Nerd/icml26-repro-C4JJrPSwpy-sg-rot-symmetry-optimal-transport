# Source and scope audit

The official repository contains separate random-order orbit-recovery and
block-order reduced-solver experiments. This reproduction follows that split:
each hidden orbit partition is first recovered from a completely shuffled cost
matrix, then the matching complete block instance is passed to the official
reduced LOT and EROT implementations.

Correctness does not rely on the authors' full solvers. Linear OT is independently
solved as a sparse SciPy/HiGHS linear program over every coupling variable.
Entropy-regularized OT is independently solved using a full-matrix Sinkhorn
iteration. Marginals, objective values, and the unique entropic plan are checked.

The paper's large orbit counts primarily benchmark hardware-dependent speed. We
instead verify the exact complexity claim by counting optimization variables:
the full solver has `(m|G|)^2` variables versus `m^2` in the reduced solver, an
exact `|G|^2` reduction. No transport states or constraints are sampled.

## Claim 3 priority audit

The challenge-provided wording recorded in the archived official verdict
snapshot is broader than SG-ROT's narrower contribution statement. Takeda et
al., *Optimal Transport with Cyclic Symmetry* (arXiv 2311.13147, first posted
2023-11-22; AAAI 2024), predates SG-ROT and supplies systematic
finite-group-symmetry algorithms for LOT and EROT, reduces the number of
optimization variables, and preserves the original optimum. Because cyclic
groups are finite groups, this contradicts the literal “first to systematically
incorporate finite group symmetries into optimal transport” wording.

The cyclic prior work does not evaluate or refute SG-ROT's narrower
arbitrary-finite-group and automatic-orbit-recovery contribution. This audit
does not establish that narrower contribution's novelty. The standard-library
evaluator applies deterministic criteria to a curated registry and verifies
artifact hashes; independent quotation verification against the archived PDF is
documented separately in the campaign work report.
