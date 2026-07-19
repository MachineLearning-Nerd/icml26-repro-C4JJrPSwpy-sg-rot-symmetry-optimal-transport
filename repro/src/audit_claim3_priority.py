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
