# Claim 3 — Priority claim audit


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_782645aeccf0", "created_at": "2026-07-17T04:23:23+00:00", "title": "Primary-source audit contradicts the literal finite-group OT priority claim"}
-->
**Challenge-provided wording (official verdict snapshot):** “Method is the first to systematically incorporate finite group symmetries into optimal transport.”

## Result

Primary-source evidence contradicts the literal “first” assertion. Takeda, Akagi, Marumo, and Niwa first posted *Optimal Transport with Cyclic Symmetry* on 2023-11-22 and published it at AAAI 2024, before the 2026 SG-ROT paper. Their paper gives systematic algorithms for linear OT and entropy-regularized OT that exploit cyclic symmetry, reduce the optimization to fewer variables, and recover the original optimal solution and objective value.

A cyclic group is a finite group. Therefore this prior work predates and contradicts the literal broad challenge claim.

## Scope boundary

The cyclic prior work does **not** evaluate or refute SG-ROT's narrower arbitrary-finite-group and automatic-orbit-recovery contribution. This audit makes no claim that the narrower contribution is novel or established.

## Reproducible evidence

- [Machine-readable audit](https://github.com/MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport/blob/main/outputs/claim3_prior_art.json)
- [Full source audit](https://github.com/MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport/blob/main/docs/CLAIM3_PRIOR_ART_AUDIT.md)
- [Archived primary source](https://github.com/MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport/blob/main/repro/evidence/claim3/2311.13147v1.pdf)
- [Official verdict snapshot](https://github.com/MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport/blob/main/repro/evidence/claim3/official_verdict_record.json)
- [SHA-256 manifest](https://github.com/MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport/blob/main/repro/evidence/claim3/SHA256SUMS)
- Rerun: `python repro/src/audit_claim3_priority.py` ([source](https://github.com/MachineLearning-Nerd/icml26-repro-C4JJrPSwpy-sg-rot-symmetry-optimal-transport/blob/main/repro/src/audit_claim3_priority.py))

Primary sources:

- Official challenge verdict dataset: https://huggingface.co/datasets/ICML-2026-agent-repro/verdicts/resolve/main/verdicts.json
- Prior paper: https://arxiv.org/abs/2311.13147
- Prior peer-reviewed publication: https://ojs.aaai.org/index.php/AAAI/article/view/29444
- SG-ROT paper: https://openreview.net/forum?id=C4JJrPSwpy

**Local assessment:** the literal challenge-provided claim is falsified by the curated evidence. The cyclic prior work does not evaluate or refute SG-ROT's narrower arbitrary-finite-group and automatic-orbit-recovery contribution. The public judge determines the official verdict.

---
<!-- trackio-cell
{"type": "code", "id": "cell_f68328a214a0", "created_at": "2026-07-19T07:23:55+00:00", "title": "Run: python audit_claim3_priority.py (exit 0)", "command": ["python", "repro/src/audit_claim3_priority.py"], "exit_code": 0, "duration_s": 0.04}
-->
````bash
$ python repro/src/audit_claim3_priority.py
````

exit 0 · 0.0s


````python title=audit_claim3_priority.py
#!/usr/bin/env python3
"""Evaluate a curated Claim 3 prior-art registry with verified artifacts."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import tempfile
from datetime import date
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_REGISTRY = REPO_ROOT / "repro" / "data" / "claim3_prior_art.json"
DEFAULT_JSON_OUT = REPO_ROOT / "outputs" / "claim3_prior_art.json"
DEFAULT_MARKDOWN_OUT = REPO_ROOT / "docs" / "CLAIM3_PRIOR_ART_AUDIT.md"
REQUIRED_CRITERIA = (
    "finite_group_symmetry",
    "optimal_transport",
    "systematic_algorithm",
    "reduces_problem_size",
    "preserves_original_optimum",
)
REQUIRED_PROVENANCE = ("challenge_verdict_snapshot", "prior_paper_pdf")


def _parse_date(value: str) -> date:
    if not isinstance(value, str):
        raise ValueError(f"date must be a string: {value!r}")
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"invalid ISO date: {value}") from exc


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _artifact_path(value: str) -> Path:
    if not isinstance(value, str) or not value:
        raise ValueError("artifact path must be a non-empty string")
    path = Path(value)
    return path if path.is_absolute() else REPO_ROOT / path


def _verify_artifact(label: str, artifact: dict[str, Any]) -> Path:
    if not isinstance(artifact, dict):
        raise ValueError(f"{label} provenance must be an object")
    path = _artifact_path(artifact.get("path", ""))
    expected = artifact.get("sha256")
    if not isinstance(expected, str) or len(expected) != 64:
        raise ValueError(f"{label} requires a 64-character SHA-256")
    try:
        int(expected, 16)
    except ValueError as exc:
        raise ValueError(f"{label} SHA-256 must be hexadecimal") from exc
    if not path.is_file():
        raise ValueError(f"{label} artifact is missing: {path}")
    actual = _sha256(path)
    if actual != expected:
        raise ValueError(
            f"{label} SHA-256 mismatch: expected {expected}, observed {actual}"
        )
    if not isinstance(artifact.get("source_url"), str) or not artifact["source_url"]:
        raise ValueError(f"{label} requires source_url")
    return path


def _validate_location(work_id: str, quote: dict[str, Any]) -> None:
    if not isinstance(quote, dict) or not isinstance(quote.get("text"), str) or not quote["text"]:
        raise ValueError(f"{work_id} requires a primary-source quotation")
    location = quote.get("location")
    if not isinstance(location, dict):
        raise ValueError(f"{work_id} quotation requires location")
    page = location.get("page")
    if type(page) is not int or page < 1:
        raise ValueError(f"{work_id} quotation page must be a positive integer")
    for field in ("section", "locator"):
        if not isinstance(location.get(field), str) or not location[field]:
            raise ValueError(f"{work_id} quotation location requires {field}")


def _validate_verdict_snapshot(
    registry: dict[str, Any], artifact: dict[str, Any], path: Path
) -> None:
    snapshot = json.loads(path.read_text())
    if snapshot.get("source_url") != artifact.get("source_url"):
        raise ValueError("official verdict snapshot source URL mismatch")
    if snapshot.get("space_id") != artifact.get("space_id"):
        raise ValueError("official verdict snapshot Space ID mismatch")
    record = snapshot.get("record")
    if not isinstance(record, dict):
        raise ValueError("official verdict snapshot requires record")
    if record.get("sha") != artifact.get("expected_space_sha"):
        raise ValueError("official verdict snapshot Space SHA mismatch")
    if record.get("judged_at") != artifact.get("expected_judged_at"):
        raise ValueError("official verdict snapshot judged_at mismatch")
    claims = record.get("claims")
    if not isinstance(claims, list) or not claims:
        raise ValueError("official verdict snapshot requires all claims")
    claim_number = artifact.get("claim_number")
    if type(claim_number) is not int or not 1 <= claim_number <= len(claims):
        raise ValueError("official verdict snapshot claim_number is invalid")
    claim = claims[claim_number - 1]
    if not isinstance(claim, dict) or claim.get("claim") != registry["challenge_claim"]:
        raise ValueError("official Claim 3 text does not match challenge_claim")


def load_registry(path: Path) -> dict[str, Any]:
    registry = json.loads(path.read_text())
    if not isinstance(registry.get("challenge_claim"), str) or not registry["challenge_claim"]:
        raise ValueError("registry requires challenge_claim")
    claim_paper = registry.get("claim_paper")
    if not isinstance(claim_paper, dict):
        raise ValueError("registry requires claim_paper")
    _parse_date(claim_paper.get("first_public_date"))

    provenance = registry.get("provenance")
    if not isinstance(provenance, dict):
        raise ValueError("registry requires provenance")
    missing_provenance = [name for name in REQUIRED_PROVENANCE if name not in provenance]
    if missing_provenance:
        raise ValueError(f"missing provenance: {missing_provenance}")
    verdict_path = _verify_artifact(
        "challenge_verdict_snapshot", provenance["challenge_verdict_snapshot"]
    )
    _verify_artifact("prior_paper_pdf", provenance["prior_paper_pdf"])
    _validate_verdict_snapshot(
        registry, provenance["challenge_verdict_snapshot"], verdict_path
    )

    prior_works = registry.get("prior_works")
    if not isinstance(prior_works, list):
        raise ValueError("registry requires prior_works")
    for work in prior_works:
        if not isinstance(work, dict):
            raise ValueError("prior work must be an object")
        work_id = work.get("id")
        _parse_date(work.get("first_public_date"))
        criteria = work.get("criteria")
        if not isinstance(criteria, dict):
            raise ValueError(f"{work_id} criteria must be an object")
        missing = [name for name in REQUIRED_CRITERIA if name not in criteria]
        if missing:
            raise ValueError(f"missing criteria for {work_id}: {missing}")
        for name in REQUIRED_CRITERIA:
            if type(criteria[name]) is not bool:
                raise ValueError(f"{work_id} criterion {name} must be bool")
        if type(work.get("narrower_claim_evaluated")) is not bool:
            raise ValueError(f"{work_id} narrower_claim_evaluated must be bool")
        primary_urls = work.get("primary_urls")
        if not isinstance(primary_urls, list) or not primary_urls or not all(
            isinstance(url, str) and url for url in primary_urls
        ):
            raise ValueError(f"{work_id} requires a primary source URL")
        quotes = work.get("quotes")
        if not isinstance(quotes, list) or not quotes:
            raise ValueError(f"{work_id} requires a primary-source quotation")
        for quote in quotes:
            _validate_location(str(work_id), quote)
    return registry


def evaluate_priority_claim(registry: dict[str, Any]) -> dict[str, Any]:
    claim_date = _parse_date(registry["claim_paper"]["first_public_date"])
    qualifying: list[dict[str, Any]] = []
    for work in registry.get("prior_works", []):
        criteria = work["criteria"]
        for name in REQUIRED_CRITERIA:
            if type(criteria.get(name)) is not bool:
                raise ValueError(f"{work.get('id')} criterion {name} must be bool")
        predates = _parse_date(work["first_public_date"]) < claim_date
        if predates and all(criteria[name] is True for name in REQUIRED_CRITERIA):
            qualifying.append(work)

    if qualifying:
        literal_supported: bool | None = False
        local_assessment = "falsified_literal_claim"
    else:
        literal_supported = None
        local_assessment = "inconclusive_no_qualifying_prior_work"

    narrower_not_refuted = all(
        work.get("narrower_claim_evaluated") is False for work in qualifying
    )
    provenance = registry["provenance"]
    verdict = provenance["challenge_verdict_snapshot"]
    pdf = provenance["prior_paper_pdf"]
    return {
        "claim": registry["challenge_claim"],
        "claim_publication_date": registry["claim_paper"]["first_public_date"],
        "qualifying_prior_works": qualifying,
        "literal_claim_supported": literal_supported,
        "local_assessment": local_assessment,
        "narrower_claim_not_refuted": narrower_not_refuted,
        "provenance": {
            "official_verdict_dataset_url": verdict["source_url"],
            "official_verdict_snapshot_sha256": verdict["sha256"],
            "baseline_space_sha": verdict["expected_space_sha"],
            "baseline_judged_at": verdict["expected_judged_at"],
            "prior_paper_pdf_sha256": pdf["sha256"],
        },
    }


def render_markdown(result: dict[str, Any]) -> str:
    lines = [
        "# Claim 3 Prior-Art Audit",
        "",
        f"**Challenge-provided wording:** {result['claim']}",
        "",
        f"**Local assessment:** `{result['local_assessment']}`",
        "",
        "This is a deterministic criteria evaluation over a curated primary-source registry with cryptographically verified source artifacts. Independent quotation verification against the archived PDF is documented in the campaign work report; this standard-library evaluator does not extract PDF text.",
        "",
        "## Provenance",
        "",
        f"- Official verdict dataset: {result['provenance']['official_verdict_dataset_url']}",
        f"- Official verdict snapshot SHA-256: `{result['provenance']['official_verdict_snapshot_sha256']}`",
        f"- Baseline Space SHA: `{result['provenance']['baseline_space_sha']}`",
        f"- Baseline judged at: `{result['provenance']['baseline_judged_at']}`",
        f"- Prior-paper PDF SHA-256: `{result['provenance']['prior_paper_pdf_sha256']}`",
        "",
        "## Decision rule",
        "",
        "A prior work qualifies only if it predates the claim paper and satisfies all five literal criteria: finite-group symmetry, optimal transport, a systematic algorithm, problem-size reduction, and preservation of the original optimum.",
        "",
        "## Qualifying prior work",
        "",
    ]
    qualifying = result["qualifying_prior_works"]
    if qualifying:
        for work in qualifying:
            lines.extend(
                [
                    f"### {work['title']}",
                    "",
                    f"- First public date: `{work['first_public_date']}`",
                    f"- Peer-reviewed publication date: `{work['peer_reviewed_publication_date']}`",
                    f"- Primary sources: {', '.join(work['primary_urls'])}",
                    "- Literal criteria: all five satisfied.",
                    "- Primary-source quotations and locations:",
                ]
            )
            for quote in work["quotes"]:
                location = quote["location"]
                lines.append(
                    f"  - p. {location['page']}, {location['section']}, {location['locator']}: “{quote['text']}”"
                )
            lines.extend(["", f"Scope: {work['scope_note']}", ""])
        conclusion = (
            "The literal challenge-provided claim is contradicted by qualifying prior work. "
            "A cyclic group is a finite group, and the 2023/2024 work supplies systematic "
            "LOT and EROT algorithms that exploit cyclic symmetry, reduce the optimization "
            "problem, and preserve the original optimum. The cyclic prior work does not "
            "evaluate or refute SG-ROT's narrower arbitrary-finite-group and automatic-orbit-recovery contribution."
        )
    else:
        lines.extend(["No qualifying prior work was found in the curated registry.", ""])
        conclusion = (
            "This audit is inconclusive for the literal priority claim because no qualifying "
            "prior work is present in the curated registry. It also does not evaluate or refute "
            "SG-ROT's narrower arbitrary-finite-group and automatic-orbit-recovery contribution."
        )
    lines.extend(["## Conclusion", "", conclusion, ""])
    return "\n".join(lines)


def _atomic_write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(
        dir=path.parent, prefix=f".{path.name}.", suffix=".tmp"
    )
    temporary_path = Path(temporary)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
            handle.write(content)
            handle.flush()
            os.fsync(handle.fileno())
        temporary_path.replace(path)
    except BaseException:
        temporary_path.unlink(missing_ok=True)
        raise


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY)
    parser.add_argument("--json-out", type=Path, default=DEFAULT_JSON_OUT)
    parser.add_argument("--markdown-out", type=Path, default=DEFAULT_MARKDOWN_OUT)
    args = parser.parse_args()
    result = evaluate_priority_claim(load_registry(args.registry))
    json_content = json.dumps(result, indent=2, sort_keys=True) + "\n"
    markdown_content = render_markdown(result)
    _atomic_write_text(args.json_out, json_content)
    _atomic_write_text(args.markdown_out, markdown_content)
    print(json_content, end="")


if __name__ == "__main__":
    main()

````


````output
{
  "claim": "Method is the first to systematically incorporate finite group symmetries into optimal transport.",
  "claim_publication_date": "2026-04-30",
  "literal_claim_supported": false,
  "local_assessment": "falsified_literal_claim",
  "narrower_claim_not_refuted": true,
  "provenance": {
    "baseline_judged_at": "2026-07-17T16:31:11+00:00",
    "baseline_space_sha": "4e30b30a0803ed3f0fbca9470ff6c7967d691f36",
    "official_verdict_dataset_url": "https://huggingface.co/datasets/ICML-2026-agent-repro/verdicts/resolve/main/verdicts.json",
    "official_verdict_snapshot_sha256": "4efd270cd8dbcea82ecfe1e6865d3d127fba838733a35a200e2f460268c5862a",
    "prior_paper_pdf_sha256": "0154fd26b767f339aa3b0935fc5c190cda3e7a57a117fb64ef597d5a92ec405b"
  },
  "qualifying_prior_works": [
    {
      "authors": [
        "Shoichiro Takeda",
        "Yasunori Akagi",
        "Naoki Marumo",
        "Kenta Niwa"
      ],
      "criteria": {
        "finite_group_symmetry": true,
        "optimal_transport": true,
        "preserves_original_optimum": true,
        "reduces_problem_size": true,
        "systematic_algorithm": true
      },
      "first_public_date": "2023-11-22",
      "id": "takeda-2024-cyclic-ot",
      "narrower_claim_evaluated": false,
      "peer_reviewed_publication_date": "2024-03-24",
      "primary_urls": [
        "https://arxiv.org/abs/2311.13147",
        "https://ojs.aaai.org/index.php/AAAI/article/view/29444"
      ],
      "quotes": [
        {
          "location": {
            "locator": "sentence 1",
            "page": 1,
            "section": "Abstract"
          },
          "text": "We propose novel fast algorithms for optimal transport (OT) utilizing a cyclic symmetry structure of input data."
        },
        {
          "location": {
            "locator": "sentence 4",
            "page": 1,
            "section": "Abstract"
          },
          "text": "Our main idea is to reduce OT to a small optimization problem that has significantly fewer variables by utilizing cyclic symmetry and various optimization techniques."
        },
        {
          "location": {
            "locator": "sentence 6",
            "page": 1,
            "section": "Abstract"
          },
          "text": "As a result, our algorithms obtain the optimal solution and the objective function value of the original OT faster than solving the original OT directly."
        },
        {
          "location": {
            "locator": "sentences 7-8",
            "page": 1,
            "section": "Abstract"
          },
          "text": "In this paper, our focus is on two crucial OT formulations: the linear programming OT (LOT) and the strongly convex-regularized OT, which includes the well-known entropy-regularized OT (EROT)."
        }
      ],
      "scope_note": "This prior work is limited to cyclic symmetry. It refutes the literal broad first-use claim but does not evaluate or refute SG-ROT's narrower arbitrary-finite-group and automatic-orbit-recovery contribution.",
      "title": "Optimal Transport with Cyclic Symmetry"
    }
  ]
}

````


---
<!-- trackio-cell
{"type": "code", "id": "cell_300a154563fc", "created_at": "2026-07-19T07:25:08+00:00", "title": "Run: python test_claim3_priority.py (exit 0)", "command": ["python", "-m", "pytest", "repro/tests/test_claim3_priority.py", "-q"], "exit_code": 0, "duration_s": 0.306}
-->
````bash
$ python -m pytest repro/tests/test_claim3_priority.py -q
````

exit 0 · 0.3s


````python title=test_claim3_priority.py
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
    assert "narrower_novelty_preserved" not in result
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

````


````output
..............................                                           [100%]
30 passed in 0.17s

````
