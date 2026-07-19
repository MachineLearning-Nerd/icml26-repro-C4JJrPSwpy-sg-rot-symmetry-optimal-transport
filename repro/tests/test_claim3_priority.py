import copy
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "repro" / "src"))

from audit_claim3_priority import evaluate_priority_claim, load_registry, render_markdown


REGISTRY = ROOT / "repro" / "data" / "claim3_prior_art.json"
SCRIPT = ROOT / "repro" / "src" / "audit_claim3_priority.py"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def copied_registry(tmp_path):
    registry = json.loads(REGISTRY.read_text())
    for key in ("challenge_verdict_snapshot", "prior_paper_pdf"):
        artifact = registry["provenance"][key]
        source = ROOT / artifact["path"]
        target = tmp_path / source.name
        shutil.copy2(source, target)
        artifact["path"] = str(target)
    path = tmp_path / "registry.json"
    path.write_text(json.dumps(registry))
    return path, registry


def write_registry(path, registry):
    path.write_text(json.dumps(registry))


def test_primary_prior_work_falsifies_literal_first_claim():
    result = evaluate_priority_claim(load_registry(REGISTRY))
    assert result["literal_claim_supported"] is False
    assert result["local_assessment"] == "falsified_literal_claim"
    assert [row["id"] for row in result["qualifying_prior_works"]] == [
        "takeda-2024-cyclic-ot"
    ]


def test_prior_work_predates_claimed_paper():
    registry = load_registry(REGISTRY)
    assert registry["prior_works"][0]["first_public_date"] < registry["claim_paper"]["first_public_date"]


def test_qualifying_prior_work_meets_every_literal_criterion():
    result = evaluate_priority_claim(load_registry(REGISTRY))
    criteria = result["qualifying_prior_works"][0]["criteria"]
    assert criteria == {
        "finite_group_symmetry": True,
        "optimal_transport": True,
        "systematic_algorithm": True,
        "reduces_problem_size": True,
        "preserves_original_optimum": True,
    }


def test_narrower_claim_is_not_refuted_or_established():
    result = evaluate_priority_claim(load_registry(REGISTRY))
    assert result["narrower_claim_not_refuted"] is True
    assert all("novelty" not in key for key in result)
    markdown = render_markdown(result)
    assert "does not evaluate or refute" in markdown
    assert "novelty is preserved" not in markdown
    assert "novelty is established" not in markdown


@pytest.mark.parametrize(
    "field",
    [
        "finite_group_symmetry",
        "optimal_transport",
        "systematic_algorithm",
        "reduces_problem_size",
        "preserves_original_optimum",
    ],
)
def test_false_criterion_prevents_falsification(field):
    registry = copy.deepcopy(load_registry(REGISTRY))
    registry["prior_works"][0]["criteria"][field] = False
    result = evaluate_priority_claim(registry)
    assert result["qualifying_prior_works"] == []
    assert result["literal_claim_supported"] is None
    assert result["local_assessment"] == "inconclusive_no_qualifying_prior_work"


@pytest.mark.parametrize("invalid", ["false", 1, 0, None])
def test_non_boolean_criterion_fails_registry_load(tmp_path, invalid):
    path, registry = copied_registry(tmp_path)
    registry["prior_works"][0]["criteria"]["finite_group_symmetry"] = invalid
    write_registry(path, registry)
    with pytest.raises(ValueError, match="must be bool"):
        load_registry(path)


@pytest.mark.parametrize("invalid", ["false", 1, 0, None])
def test_non_boolean_criterion_fails_direct_evaluation(invalid):
    registry = copy.deepcopy(load_registry(REGISTRY))
    registry["prior_works"][0]["criteria"]["finite_group_symmetry"] = invalid
    with pytest.raises(ValueError, match="must be bool"):
        evaluate_priority_claim(registry)


def test_late_prior_work_prevents_falsification():
    registry = copy.deepcopy(load_registry(REGISTRY))
    registry["prior_works"][0]["first_public_date"] = "2026-05-01"
    result = evaluate_priority_claim(registry)
    assert result["qualifying_prior_works"] == []
    assert result["literal_claim_supported"] is None


def test_registry_requires_primary_source_quotes(tmp_path):
    path, registry = copied_registry(tmp_path)
    registry["prior_works"][0]["quotes"] = []
    write_registry(path, registry)
    with pytest.raises(ValueError, match="primary-source quotation"):
        load_registry(path)


def test_registry_requires_quote_location(tmp_path):
    path, registry = copied_registry(tmp_path)
    del registry["prior_works"][0]["quotes"][0]["location"]["page"]
    write_registry(path, registry)
    with pytest.raises(ValueError, match="page must be a positive integer"):
        load_registry(path)


def test_missing_pdf_artifact_fails_closed(tmp_path):
    path, registry = copied_registry(tmp_path)
    Path(registry["provenance"]["prior_paper_pdf"]["path"]).unlink()
    with pytest.raises(ValueError, match="artifact is missing"):
        load_registry(path)


def test_mismatched_pdf_artifact_fails_closed(tmp_path):
    path, registry = copied_registry(tmp_path)
    pdf = Path(registry["provenance"]["prior_paper_pdf"]["path"])
    pdf.write_bytes(pdf.read_bytes() + b"tampered")
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        load_registry(path)


def test_missing_verdict_snapshot_fails_closed(tmp_path):
    path, registry = copied_registry(tmp_path)
    Path(registry["provenance"]["challenge_verdict_snapshot"]["path"]).unlink()
    with pytest.raises(ValueError, match="artifact is missing"):
        load_registry(path)


def test_mismatched_verdict_snapshot_fails_closed(tmp_path):
    path, registry = copied_registry(tmp_path)
    snapshot = Path(registry["provenance"]["challenge_verdict_snapshot"]["path"])
    snapshot.write_bytes(snapshot.read_bytes() + b"tampered")
    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        load_registry(path)


def test_official_claim_text_must_match_registry(tmp_path):
    path, registry = copied_registry(tmp_path)
    provenance = registry["provenance"]["challenge_verdict_snapshot"]
    snapshot_path = Path(provenance["path"])
    snapshot = json.loads(snapshot_path.read_text())
    snapshot["record"]["claims"][2]["claim"] = "different challenge wording"
    snapshot_path.write_text(json.dumps(snapshot, sort_keys=True))
    provenance["sha256"] = sha256(snapshot_path)
    write_registry(path, registry)
    with pytest.raises(ValueError, match="Claim 3 text"):
        load_registry(path)


def test_official_verdict_provenance_is_exact():
    registry = load_registry(REGISTRY)
    provenance = registry["provenance"]["challenge_verdict_snapshot"]
    assert provenance["source_url"] == (
        "https://huggingface.co/datasets/ICML-2026-agent-repro/verdicts/"
        "resolve/main/verdicts.json"
    )
    assert provenance["expected_space_sha"] == "4e30b30a0803ed3f0fbca9470ff6c7967d691f36"
    assert provenance["expected_judged_at"] == "2026-07-17T16:31:11+00:00"
    assert provenance["claim_number"] == 3


def test_render_markdown_is_inconclusive_without_qualifying_work():
    registry = copy.deepcopy(load_registry(REGISTRY))
    registry["prior_works"][0]["criteria"]["finite_group_symmetry"] = False
    result = evaluate_priority_claim(registry)
    markdown = render_markdown(result)
    assert "inconclusive_no_qualifying_prior_work" in markdown
    assert "No qualifying prior work was found" in markdown
    assert "This audit is inconclusive" in markdown
    assert "is contradicted by qualifying prior work" not in markdown


def test_render_markdown_describes_curated_evaluator_accurately():
    markdown = render_markdown(evaluate_priority_claim(load_registry(REGISTRY)))
    assert "curated primary-source registry" in markdown
    assert "cryptographically verified source artifacts" in markdown
    assert "does not extract PDF text" in markdown
    assert "Challenge-provided wording" in markdown


def test_cli_runs_from_different_cwd_with_explicit_outputs(tmp_path):
    json_out = tmp_path / "result.json"
    markdown_out = tmp_path / "result.md"
    completed = subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            "--json-out",
            str(json_out),
            "--markdown-out",
            str(markdown_out),
        ],
        cwd=tmp_path,
        check=True,
        capture_output=True,
        text=True,
    )
    result = json.loads(json_out.read_text())
    markdown = markdown_out.read_text()
    assert result["literal_claim_supported"] is False
    assert result["narrower_claim_not_refuted"] is True
    assert "Challenge-provided wording" in markdown
    assert "falsified_literal_claim" in completed.stdout
    assert list(tmp_path.glob(".*.tmp")) == []


def test_bare_cli_uses_repository_relative_defaults_from_different_cwd(tmp_path):
    subprocess.run([sys.executable, str(SCRIPT)], cwd=tmp_path, check=True, capture_output=True)
    result = json.loads((ROOT / "outputs" / "claim3_prior_art.json").read_text())
    markdown = (ROOT / "docs" / "CLAIM3_PRIOR_ART_AUDIT.md").read_text()
    assert result["literal_claim_supported"] is False
    assert result["narrower_claim_not_refuted"] is True
    assert "Challenge-provided wording" in markdown
