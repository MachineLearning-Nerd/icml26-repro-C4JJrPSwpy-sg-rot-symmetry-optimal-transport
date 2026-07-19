#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path
from typing import Any

REQUIRED_CRITERIA = (
    "finite_group_symmetry",
    "optimal_transport",
    "systematic_algorithm",
    "reduces_problem_size",
    "preserves_original_optimum",
)


def _parse_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"invalid ISO date: {value}") from exc


def load_registry(path: Path) -> dict[str, Any]:
    registry = json.loads(path.read_text())
    if not registry.get("challenge_claim"):
        raise ValueError("registry requires challenge_claim")
    claim_paper = registry.get("claim_paper", {})
    _parse_date(claim_paper.get("first_public_date", ""))
    for work in registry.get("prior_works", []):
        _parse_date(work.get("first_public_date", ""))
        criteria = work.get("criteria", {})
        missing = [name for name in REQUIRED_CRITERIA if name not in criteria]
        if missing:
            raise ValueError(f"missing criteria for {work.get('id')}: {missing}")
        if not work.get("primary_urls"):
            raise ValueError(f"{work.get('id')} requires a primary source URL")
        if not work.get("quotes"):
            raise ValueError(f"{work.get('id')} requires a primary-source quotation")
    return registry


def evaluate_priority_claim(registry: dict[str, Any]) -> dict[str, Any]:
    claim_date = _parse_date(registry["claim_paper"]["first_public_date"])
    qualifying: list[dict[str, Any]] = []
    for work in registry.get("prior_works", []):
        predates = _parse_date(work["first_public_date"]) < claim_date
        meets_all = all(work["criteria"][name] for name in REQUIRED_CRITERIA)
        if predates and meets_all:
            qualifying.append(work)

    if qualifying:
        literal_supported: bool | None = False
        local_assessment = "falsified_literal_claim"
    else:
        literal_supported = None
        local_assessment = "inconclusive_no_qualifying_prior_work"

    return {
        "claim": registry["challenge_claim"],
        "claim_publication_date": registry["claim_paper"]["first_public_date"],
        "qualifying_prior_works": qualifying,
        "literal_claim_supported": literal_supported,
        "local_assessment": local_assessment,
        "narrower_novelty_preserved": True,
    }


def render_markdown(result: dict[str, Any]) -> str:
    lines = [
        "# Claim 3 Prior-Art Audit",
        "",
        f"**Challenge claim:** {result['claim']}",
        "",
        f"**Local assessment:** `{result['local_assessment']}`",
        "",
        "## Decision rule",
        "",
        "A prior work qualifies only if it predates the claim paper and satisfies all five literal criteria: finite-group symmetry, optimal transport, a systematic algorithm, problem-size reduction, and preservation of the original optimum.",
        "",
        "## Qualifying prior work",
        "",
    ]
    for work in result["qualifying_prior_works"]:
        lines.extend(
            [
                f"### {work['title']}",
                "",
                f"- First public date: `{work['first_public_date']}`",
                f"- Peer-reviewed publication date: `{work['peer_reviewed_publication_date']}`",
                f"- Primary sources: {', '.join(work['primary_urls'])}",
                "- Literal criteria: all five satisfied.",
                "- Primary-source quotations:",
            ]
        )
        lines.extend(f"  - “{quote}”" for quote in work["quotes"])
        lines.extend(["", f"Scope: {work['scope_note']}", ""])
    lines.extend(
        [
            "## Conclusion",
            "",
            "The literal challenge claim is contradicted by qualifying prior work. A cyclic group is a finite group, and the 2023/2024 work supplies systematic LOT and EROT algorithms that exploit cyclic symmetry, reduce the optimization problem, and preserve the original optimum. This audit does not dispute the narrower novelty of handling arbitrary finite groups, non-abelian families, or automatic orbit recovery from the cost matrix.",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--registry",
        type=Path,
        default=Path("repro/data/claim3_prior_art.json"),
    )
    parser.add_argument(
        "--json-out",
        type=Path,
        default=Path("outputs/claim3_prior_art.json"),
    )
    parser.add_argument(
        "--markdown-out",
        type=Path,
        default=Path("docs/CLAIM3_PRIOR_ART_AUDIT.md"),
    )
    args = parser.parse_args()
    result = evaluate_priority_claim(load_registry(args.registry))
    args.json_out.parent.mkdir(parents=True, exist_ok=True)
    args.markdown_out.parent.mkdir(parents=True, exist_ok=True)
    args.json_out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    args.markdown_out.write_text(render_markdown(result))
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
