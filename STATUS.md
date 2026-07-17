# STATUS — SG-ROT (`C4JJrPSwpy`)

**Session:** autoloop. **Last updated:** 2026-07-17. **State:** locally complete;
publication queued.

Public GitHub: `MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport`
(initial evidence commit `7f1e85f`).

## Evidence

- Exact orbit recovery from independently shuffled source/target cost matrices:
  10/10 partitions across five group families.
- Associated block-permutation algebra recovered for all five complete instances.
- LOT reduced-vs-full objective error ≤`2.22e-16`; EROT objective error
  ≤`3.94e-14`; EROT plan error ≤`2.33e-14`.
- Exact solver-variable reductions: 49× (`Z7`), 64× (`D8`), 144× (`T`),
  576× (`O`), and 3,600× (`I`).
- 20/20 tests and three symmetry-breaking controls pass.

## Next

Trackio and public GitHub are complete. Publish `DineshAI/C4JJrPSwpy` after the
daily Space quota resets (latest attempt: HTTP 429, about 22h remaining), then
verify tags/artifacts and request verdict.
