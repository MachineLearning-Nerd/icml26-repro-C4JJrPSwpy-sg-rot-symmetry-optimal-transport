# Branch and history audit

## Required final state

| Item | Required state |
|---|---|
| Repository | `MachineLearning-Nerd/icml26-sg-rot-symmetry-optimal-transport` |
| Default branch | `main` |
| Published branches | exactly `main` |
| Retired/generated branches | no `master`, `orx`, session, or legacy-slug branch |
| Commit author and committer | `MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>` |
| Co-author trailers | none |

The source repository started as
`icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport` and already had a
single `main` branch. Publication changes rename the repository to the concise
paper-based slug, retain only `main`, and normalize every reachable commit's
author and committer identity to the collection identity.

`main` is the complete paper release path. Claim-specific work is represented
by files and evidence ledgers, not by hidden or generated branches.

## Verification

```bash
python verify_final.py
```

The verifier checks local refs, the final `origin` URL, required documentation,
canonical identities, absence of co-author trailers, committed finite metrics,
artifact hashes, a clean worktree, and the focused tests. The final GitHub API
check additionally records the default branch, exact published branch list,
repository metadata, tip, and remote commit identities in the collection
tracker.
