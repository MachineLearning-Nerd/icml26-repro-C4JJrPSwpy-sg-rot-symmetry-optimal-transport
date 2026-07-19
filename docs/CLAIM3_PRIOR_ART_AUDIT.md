# Claim 3 Prior-Art Audit

**Challenge claim:** Method is the first to systematically incorporate finite group symmetries into optimal transport.

**Local assessment:** `falsified_literal_claim`

## Decision rule

A prior work qualifies only if it predates the claim paper and satisfies all five literal criteria: finite-group symmetry, optimal transport, a systematic algorithm, problem-size reduction, and preservation of the original optimum.

## Qualifying prior work

### Optimal Transport with Cyclic Symmetry

- First public date: `2023-11-22`
- Peer-reviewed publication date: `2024-03-24`
- Primary sources: https://arxiv.org/abs/2311.13147, https://ojs.aaai.org/index.php/AAAI/article/view/29444
- Literal criteria: all five satisfied.
- Primary-source quotations:
  - “We propose novel fast algorithms for optimal transport (OT) utilizing a cyclic symmetry structure of input data.”
  - “Our main idea is to reduce OT to a small optimization problem that has significantly fewer variables by utilizing cyclic symmetry and various optimization techniques.”
  - “As a result, our algorithms obtain the optimal solution and the objective function value of the original OT faster than solving the original OT directly.”
  - “In this paper, our focus is on two crucial OT formulations: the linear programming OT (LOT) and the strongly convex-regularized OT, which includes the well-known entropy-regularized OT (EROT).”

Scope: This prior work is limited to cyclic symmetry. It refutes the literal broad first-use claim but does not refute narrower novelty for arbitrary finite groups or automatic orbit recovery.

## Conclusion

The literal challenge claim is contradicted by qualifying prior work. A cyclic group is a finite group, and the 2023/2024 work supplies systematic LOT and EROT algorithms that exploit cyclic symmetry, reduce the optimization problem, and preserve the original optimum. This audit does not dispute the narrower novelty of handling arbitrary finite groups, non-abelian families, or automatic orbit recovery from the cost matrix.
