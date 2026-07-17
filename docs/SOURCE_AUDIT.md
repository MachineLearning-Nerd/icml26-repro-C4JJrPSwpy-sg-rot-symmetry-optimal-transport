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
