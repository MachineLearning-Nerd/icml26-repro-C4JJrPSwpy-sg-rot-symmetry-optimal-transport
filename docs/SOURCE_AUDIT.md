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

The literal challenge wording is broader than the paper's defensible narrower
novelty. Takeda et al., *Optimal Transport with Cyclic Symmetry* (arXiv
2311.13147, first posted 2023-11-22; AAAI 2024), predates SG-ROT and supplies
systematic finite-group-symmetry algorithms for LOT and EROT, reduces the number
of optimization variables, and preserves the original optimum. Because cyclic
groups are finite groups, this contradicts the literal “first to systematically
incorporate finite group symmetries into optimal transport” wording.

The audit does not claim that Takeda et al. handle arbitrary finite groups,
non-abelian rotational groups, unknown group actions, or automatic orbit
recovery. Those narrower SG-ROT contributions remain outside the falsification.
