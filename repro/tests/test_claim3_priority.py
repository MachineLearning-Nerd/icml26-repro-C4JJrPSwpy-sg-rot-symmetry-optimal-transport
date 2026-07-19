import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "repro" / "src"))

from audit_claim3_priority import evaluate_priority_claim, load_registry


REGISTRY = ROOT / "repro" / "data" / "claim3_prior_art.json"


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


def test_narrower_arbitrary_group_novelty_is_not_overclaimed():
    result = evaluate_priority_claim(load_registry(REGISTRY))
    assert result["narrower_novelty_preserved"] is True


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
def test_missing_criterion_prevents_falsification(field):
    registry = copy.deepcopy(load_registry(REGISTRY))
    registry["prior_works"][0]["criteria"][field] = False
    result = evaluate_priority_claim(registry)
    assert result["qualifying_prior_works"] == []
    assert result["literal_claim_supported"] is None
    assert result["local_assessment"] == "inconclusive_no_qualifying_prior_work"


def test_late_prior_work_prevents_falsification():
    registry = copy.deepcopy(load_registry(REGISTRY))
    registry["prior_works"][0]["first_public_date"] = "2026-05-01"
    result = evaluate_priority_claim(registry)
    assert result["qualifying_prior_works"] == []
    assert result["literal_claim_supported"] is None


def test_registry_requires_primary_source_quotes(tmp_path):
    registry = load_registry(REGISTRY)
    registry["prior_works"][0]["quotes"] = []
    path = tmp_path / "registry.json"
    path.write_text(json.dumps(registry))
    with pytest.raises(ValueError, match="primary-source quotation"):
        load_registry(path)
