# Claim 3 Prior-Art Audit

**Challenge-provided wording:** Method is the first to systematically incorporate finite group symmetries into optimal transport.

**Local assessment:** `falsified_literal_claim`

This is a deterministic criteria evaluation over a curated primary-source registry with cryptographically verified source artifacts. Independent quotation verification against the archived PDF is documented in the campaign work report; this standard-library evaluator does not extract PDF text.

## Provenance

- Official verdict dataset: https://huggingface.co/datasets/ICML-2026-agent-repro/verdicts/resolve/main/verdicts.json
- Official verdict snapshot SHA-256: `4efd270cd8dbcea82ecfe1e6865d3d127fba838733a35a200e2f460268c5862a`
- Baseline Space SHA: `4e30b30a0803ed3f0fbca9470ff6c7967d691f36`
- Baseline judged at: `2026-07-17T16:31:11+00:00`
- Prior-paper PDF SHA-256: `0154fd26b767f339aa3b0935fc5c190cda3e7a57a117fb64ef597d5a92ec405b`

## Decision rule

A prior work qualifies only if it predates the claim paper and satisfies all five literal criteria: finite-group symmetry, optimal transport, a systematic algorithm, problem-size reduction, and preservation of the original optimum.

## Qualifying prior work

### Optimal Transport with Cyclic Symmetry

- First public date: `2023-11-22`
- Peer-reviewed publication date: `2024-03-24`
- Primary sources: https://arxiv.org/abs/2311.13147, https://ojs.aaai.org/index.php/AAAI/article/view/29444
- Literal criteria: all five satisfied.
- Primary-source quotations and locations:
  - p. 1, Abstract, sentence 1: “We propose novel fast algorithms for optimal transport (OT) utilizing a cyclic symmetry structure of input data.”
  - p. 1, Abstract, sentence 4: “Our main idea is to reduce OT to a small optimization problem that has significantly fewer variables by utilizing cyclic symmetry and various optimization techniques.”
  - p. 1, Abstract, sentence 6: “As a result, our algorithms obtain the optimal solution and the objective function value of the original OT faster than solving the original OT directly.”
  - p. 1, Abstract, sentences 7-8: “In this paper, our focus is on two crucial OT formulations: the linear programming OT (LOT) and the strongly convex-regularized OT, which includes the well-known entropy-regularized OT (EROT).”

Scope: This prior work is limited to cyclic symmetry. It refutes the literal broad first-use claim but does not evaluate or refute SG-ROT's narrower arbitrary-finite-group and automatic-orbit-recovery contribution.

## Conclusion

The literal challenge-provided claim is contradicted by qualifying prior work. A cyclic group is a finite group, and the 2023/2024 work supplies systematic LOT and EROT algorithms that exploit cyclic symmetry, reduce the optimization problem, and preserve the original optimum. The cyclic prior work does not evaluate or refute SG-ROT's narrower arbitrary-finite-group and automatic-orbit-recovery contribution.
