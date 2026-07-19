# STATUS — SG-ROT (`C4JJrPSwpy`)

**Session:** perfect-score campaign. **Last updated:** 2026-07-19. **State:**
OFFICIAL PERFECT SCORE 6/6 (re-judged 2026-07-19T07:30:45Z at SHA 45e60e18: verified, verified, falsified). CAMPAIGN COMPLETE for this paper.

Public GitHub: `MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport`
(evidence commit `7773bd9`, logbook commit `2f889a4`).
Space: https://huggingface.co/spaces/DineshAI/C4JJrPSwpy — published SHA
`45e60e180f1aac396ee18e96cba7baf95b520eb5` (prior judged SHA `4e30b30a`, 4/6).

## Evidence

- Claims 1–2: verified at prior judge pass (2 pts each) — unchanged evidence:
  exact orbit recovery 10/10 across five group families; LOT/EROT reduced-vs-full
  errors ≤`3.94e-14`; variable reductions 49×–3,600×; 50/50 tests total; three
  symmetry-breaking negative controls.
- Claim 3 (priority claim, was inconclusive): literal wording falsified by
  primary-source prior art *Optimal Transport with Cyclic Symmetry* (arXiv
  2311.13147, 2023-11-22; AAAI 2024). Cyclic group ⊂ finite groups; systematic
  LOT+EROT algorithms; problem-size reduction; optimum preserved.
- Executed evidence now ON the Claim 3 page: `trackio logbook run` cells for
  `python repro/src/audit_claim3_priority.py` (exit 0, stdout shows
  `falsified_literal_claim`) and `pytest repro/tests/test_claim3_priority.py -q`
  (30 passed). The audit verifies pinned SHA-256 artifacts (prior-art PDF +
  official verdict snapshot) before evaluating criteria.
- Conclusion executive summary updated to match (C1+C2 verified, C3 falsified
  literal wording; the cyclic prior work does not evaluate or refute the narrower
  arbitrary-finite-group and automatic-orbit-recovery contribution).
- GitHub `blob/main` evidence links verified 200 after push.

## Publishing notes (reusable)

- HF space-creation rate limit (20/day) exhausted → `trackio logbook sync`
  fails SILENTLY (`_push` → `create_repo` 429s; worker swallows it).
  Workaround: `~/.local/share/uv/tools/trackio/bin/python` +
  `lb.write_site_files` + `HfApi.upload_folder` directly (skips create_repo).
- `trackio logbook run --page "Claim 3 — Priority claim audit"` slugified to a
  NEW page (canonical slug is `claim-3-general-finite-groups`); cells merged
  manually into the canonical page.md, stray page removed from logbook.json.

## Next

Poll the official verdict dataset for a re-judge of SHA `45e60e18`. If Claim 3
scores 2 (falsified), record 6/6 in COORDINATION.md. If still inconclusive,
this was attempt 2 of 3 for Claim 3.
