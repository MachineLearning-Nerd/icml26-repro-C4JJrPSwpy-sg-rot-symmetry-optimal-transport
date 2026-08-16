# Claim-to-evidence audit

This ledger maps the paper's substantive claims to executable producers,
independent checks, committed artifacts, and evidence boundaries.

## Claim 1 — orbit decomposition and block algebra

### Production path

1. `repro/src/run_sgrot.py:transformations` calls the vendored official
   `SymmetryDataGenerator` for the five supported group families.
2. `make_instance` creates three base orbits, applies every group transform,
   creates invariant marginals, and applies a common random permutation.
3. `recover_orbits` groups rows and columns by sorted cost signatures.
4. `exact_partition_match` compares the recovered equivalence relations with
   the hidden group-element labels.
5. `permutation_matrix` checks the block algebra; every recovered row must be a
   permutation of all group elements.

### Stored evidence

`outputs/summary.json` records exact recovery for `Z7`, `D8`, `T12`, `O24`, and
`I60`. The aggregate fields `claim_1.all_orbit_partitions_exact` and
`claim_1.all_block_algebras_recovered` are both `true`. The three negative
controls in `negative_controls` show that point, cost, and marginal violations
are not silently accepted.

This is `SUPPORTED_FINITE_EXACT`: it is strong finite instance evidence, not an
independent proof for every admissible group or cost matrix.

## Claim 2 — reduced LOT and EROT preserve the tested optimum

### Production path

`repro/src/run_sgrot.py:run_group` keeps the random-order recovery experiment
separate from the block-order solver experiment. For the matching block
instance it:

- calls official `src.core.compute_OR_SG_LOT.compute_OR_SG_LOT`;
- calls official `src.core.compute_OR_SG_EROT.compute_OR_SG_EROT`;
- reconstructs full plans with the recovered block permutation;
- solves full LOT independently with `scipy.optimize.linprog` and sparse
  coupling constraints; and
- solves full EROT independently with a full-matrix Sinkhorn iteration.

The audit checks objective values, row and column marginals, and EROT plan
Frobenius error. It also counts full versus reduced optimization variables.

### Stored evidence

The committed aggregate reports:

- maximum LOT objective error: `2.220446049250313e-16`;
- maximum EROT objective error: `3.930189507173054e-14`;
- maximum EROT plan Frobenius error: `2.323188247580494e-14`;
- exact variable reductions: `Z=49x`, `D=64x`, `T=144x`, `O=576x`, `I=3600x`.

This is `SUPPORTED_FINITE_INDEPENDENT_SOLVER`. Solver times are recorded per
instance but are not treated as reproducible evidence because they depend on
the local numerical stack.

## Claim 3 — finite-group coverage and priority wording

### Algorithmic coverage path

`GROUPS` in `repro/src/run_sgrot.py` explicitly enumerates cyclic, dihedral,
 tetrahedral, octahedral, and icosahedral families. `test_sgrot.py` checks all
five families, orbit recovery, block algebra, solver agreement, exact reduction
factors, and symmetry-breaking controls. This supports
`SUPPORTED_FINITE_ALGORITHMIC` for the recorded configurations.

### Priority-audit path

`repro/src/audit_claim3_priority.py` loads
`repro/data/claim3_prior_art.json`, verifies the SHA-256 of
`official_verdict_record.json` and the archived prior-paper PDF, validates
quote locations and dates, and applies five explicit criteria:

1. finite-group symmetry;
2. optimal transport;
3. a systematic algorithm;
4. problem-size reduction; and
5. preservation of the original optimum.

The evaluator finds *Optimal Transport with Cyclic Symmetry* (Takeda et al.) as
a qualifying work predating the 30 April 2026 claim paper. Therefore the local
assessment is `falsified_literal_claim` for the broad “first” wording. The
registry marks the narrower arbitrary-finite-group and automatic-orbit-recovery
contribution as not evaluated by that prior work; this release makes no novelty
claim about it.

## Tests and controls

The repository currently has 50 focused tests: numerical and control tests in
`repro/tests/test_sgrot.py`, plus provenance and tamper-resistance tests in
`repro/tests/test_claim3_priority.py`. `verify_final.py` reruns the suite and
checks the committed discrete coverage and tolerance thresholds.

## Not reproduced

The official large-scale application experiments, external datasets, GPU
environment, figures, and all claims not represented by the finite paths above
are `NOT_REPRODUCED`. Vendored official files establish provenance; they are not
counted as independently regenerated results.
