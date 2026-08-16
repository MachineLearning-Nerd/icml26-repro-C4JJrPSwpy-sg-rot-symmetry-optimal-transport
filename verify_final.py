#!/usr/bin/env python3
"""Fail-closed release verifier for the SG-ROT evidence audit."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FINAL_REMOTE = "https://github.com/MachineLearning-Nerd/icml26-sg-rot-symmetry-optimal-transport"
CANONICAL_NAME = "MachineLearning-Nerd"
CANONICAL_EMAIL = "MachineLearning-Nerd@users.noreply.github.com"
OFFICIAL_COMMIT = "8065b3962a2ab3449b39667f1a437914be989eb7"
GROUPS = ["Z", "D", "T", "O", "I"]


def fail(message: str) -> None:
    raise SystemExit(f"VERIFY_FAIL: {message}")


def run(*args: str) -> str:
    result = subprocess.run(args, cwd=ROOT, text=True, capture_output=True, check=False)
    if result.returncode:
        fail(f"command failed: {' '.join(args)}\n{result.stdout}{result.stderr}")
    return result.stdout.strip()


def require_files() -> None:
    required = [
        "README.md",
        "STATUS.md",
        "CLAIM_EVIDENCE.md",
        "SOURCE_MANIFEST.md",
        "BRANCH_AUDIT.md",
        "CITATION.cff",
        "requirements.txt",
        "verify_final.py",
        "docs/SOURCE_AUDIT.md",
        "docs/CLAIM3_PRIOR_ART_AUDIT.md",
        "repro/src/run_sgrot.py",
        "repro/src/audit_claim3_priority.py",
        "repro/tests/test_sgrot.py",
        "repro/tests/test_claim3_priority.py",
        "repro/data/claim3_prior_art.json",
        "outputs/summary.json",
        "outputs/claim3_prior_art.json",
        "repro/evidence/claim3/2311.13147v1.pdf",
        "repro/evidence/claim3/official_verdict_record.json",
        "repro/evidence/claim3/SHA256SUMS",
        "official/README.md",
        "official/src/core/compute_OR_SG_LOT.py",
        "official/src/core/compute_OR_SG_EROT.py",
        "official/src/dataset/symmetry_data_generator.py",
    ]
    missing = [path for path in required if not (ROOT / path).is_file()]
    if missing:
        fail(f"missing required files: {', '.join(missing)}")


def check_docs() -> None:
    readme = (ROOT / "README.md").read_text()
    evidence = (ROOT / "CLAIM_EVIDENCE.md").read_text()
    manifest = (ROOT / "SOURCE_MANIFEST.md").read_text()
    branch_audit = (ROOT / "BRANCH_AUDIT.md").read_text()
    source_audit = (ROOT / "docs/SOURCE_AUDIT.md").read_text()
    status = (ROOT / "STATUS.md").read_text()
    citation = (ROOT / "CITATION.cff").read_text()
    for marker in (
        "Optimal Transport with Symmetry Groups",
        "Jiechao Zhang",
        "Wei Zeng",
        "OpenReview C4JJrPSwpy",
        "REFUTED_AS_STATED",
        "NOT_REPRODUCED",
        "Thank you",
        "run_sgrot.py",
    ):
        if marker not in readme:
            fail(f"README is missing marker: {marker}")
    for marker in (
        "Claim 1",
        "Claim 2",
        "Claim 3",
        "recover_orbits",
        "compute_OR_SG_LOT",
        "full-matrix Sinkhorn",
        "falsified_literal_claim",
        "NOT_REPRODUCED",
    ):
        if marker not in evidence:
            fail(f"claim evidence is missing marker: {marker}")
    for marker in (OFFICIAL_COMMIT, "repro/src/run_sgrot.py", "2311.13147v1.pdf"):
        if marker not in manifest or marker not in source_audit:
            fail(f"source provenance is missing marker: {marker}")
    for marker in ("main", "master", "orx", "Co-author trailers", "MachineLearning-Nerd"):
        if marker not in branch_audit:
            fail(f"branch audit is missing marker: {marker}")
    for marker in ("repository-code:", "openreview.net", "Zhang", "Zeng"):
        if marker not in citation:
            fail(f"citation file is missing marker: {marker}")
    if "icml26-repro-C4JJrPSwpy" in readme or "icml26-repro-C4JJrPSwpy" in status:
        fail("legacy repository slug remains in release docs")
    requirements = [line for line in (ROOT / "requirements.txt").read_text().splitlines() if line]
    if requirements != [
        "numpy==2.5.1",
        "scipy==1.18.0",
        "POT==0.9.7",
        "pandas==3.0.3",
        "matplotlib==3.11.0",
        "pytest==9.1.1",
    ]:
        fail("requirements.txt changed from the audited pinned environment")


def check_git_state() -> None:
    if sys.version_info < (3, 12):
        fail("Python 3.12 or newer is required by the pinned environment")
    if run("git", "branch", "--show-current") != "main":
        fail("current branch is not main")
    remote = run("git", "remote", "get-url", "origin").removesuffix(".git")
    if remote != FINAL_REMOTE:
        fail(f"origin is {remote!r}, expected {FINAL_REMOTE!r}")
    if run("git", "status", "--porcelain"):
        fail("working tree is not clean")
    local_refs = run("git", "for-each-ref", "--format=%(refname)", "refs/heads").splitlines()
    if local_refs != ["refs/heads/main"]:
        fail(f"local branches are not exactly main: {local_refs}")
    refs = run("git", "for-each-ref", "--format=%(refname)", "refs/heads", "refs/remotes").splitlines()
    if any(ref.endswith("/master") or ref.endswith("/orx") for ref in refs):
        fail(f"retired/generated branch remains: {refs}")
    if any("icml26-repro-C4JJrPSwpy" in ref for ref in refs):
        fail(f"old repository slug remains in refs: {refs}")
    records = run("git", "log", "--all", "--format=%H%x00%an%x00%ae%x00%cn%x00%ce").splitlines()
    if not records:
        fail("no reachable commits")
    for record in records:
        fields = record.split("\x00")
        if len(fields) != 5:
            fail(f"malformed commit record: {record}")
        _, author, author_email, committer, committer_email = fields
        if (author, author_email, committer, committer_email) != (
            CANONICAL_NAME,
            CANONICAL_EMAIL,
            CANONICAL_NAME,
            CANONICAL_EMAIL,
        ):
            fail(f"non-canonical commit identity: {record}")
    messages = run("git", "log", "--all", "--format=%B")
    if any(line.lower().startswith("co-authored-by:") for line in messages.splitlines()):
        fail("a reachable commit contains a co-author trailer")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_hashes() -> None:
    for line in (ROOT / "repro/evidence/claim3/SHA256SUMS").read_text().splitlines():
        if not line.strip():
            continue
        expected, relative = line.split(None, 1)
        path = ROOT / relative
        if not path.is_file() or sha256(path) != expected:
            fail(f"artifact checksum failed: {relative}")


def check_outputs() -> None:
    data = json.loads((ROOT / "outputs/summary.json").read_text())
    groups = data.get("groups")
    if not isinstance(groups, list) or [row.get("group") for row in groups] != GROUPS:
        fail(f"group coverage changed: {groups}")
    if len(groups) != 5 or any(row.get("orbits") != 3 for row in groups):
        fail("group instance shape changed")
    c1 = data.get("claim_1", {})
    if c1.get("all_orbit_partitions_exact") is not True or c1.get("all_block_algebras_recovered") is not True:
        fail(f"Claim 1 failed: {c1}")
    c2 = data.get("claim_2", {})
    if c2.get("max_lot_objective_error", 1) >= 1e-12:
        fail(f"LOT threshold failed: {c2}")
    if c2.get("max_erot_objective_error", 1) >= 1e-11:
        fail(f"EROT objective threshold failed: {c2}")
    if c2.get("max_erot_plan_fro_error", 1) >= 1e-11:
        fail(f"EROT plan threshold failed: {c2}")
    if c2.get("variable_reduction_factors") != {
        "Z": 49.0, "D": 64.0, "T": 144.0, "O": 576.0, "I": 3600.0
    }:
        fail(f"reduction factors changed: {c2}")
    c3 = data.get("claim_3", {})
    if c3.get("group_families") != GROUPS or c3.get("all_exact") is not True:
        fail(f"finite Claim 3 coverage changed: {c3}")
    controls = data.get("negative_controls", {})
    for key in ("point_perturbation_rejected", "random_cost_rejected", "noninvariant_marginal_detected"):
        if controls.get(key) is not True:
            fail(f"negative control failed: {controls}")
    priority = json.loads((ROOT / "outputs/claim3_prior_art.json").read_text())
    if priority.get("local_assessment") != "falsified_literal_claim":
        fail(f"priority assessment changed: {priority}")
    if priority.get("literal_claim_supported") is not False or priority.get("narrower_claim_not_refuted") is not True:
        fail(f"priority claim boundary changed: {priority}")
    prior_ids = [row.get("id") for row in priority.get("qualifying_prior_works", [])]
    if prior_ids != ["takeda-2024-cyclic-ot"]:
        fail(f"qualifying prior work changed: {prior_ids}")


def check_tests() -> None:
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    output = f"{result.stdout}\n{result.stderr}"
    if result.returncode:
        fail(f"focused tests failed:\n{output}")
    if "50 passed" not in output:
        fail(f"focused test count changed:\n{output}")


def main() -> None:
    require_files()
    check_docs()
    check_git_state()
    check_hashes()
    check_outputs()
    check_tests()
    print("FINAL_VERIFICATION_PASS")
    print(f"repository={FINAL_REMOTE}")
    print("branch=main")
    print(f"reachable_commits={len(run('git', 'rev-list', '--all').splitlines())}")
    print("commit_identity=canonical")
    print("claim_boundaries=PASS")
    print("focused_tests=PASS")


if __name__ == "__main__":
    main()
