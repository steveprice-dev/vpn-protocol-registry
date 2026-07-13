#!/usr/bin/env python3
"""Shared, dependency-free registry helpers."""

from __future__ import annotations

import csv
import io
import json
from collections import Counter
from datetime import date, timedelta
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
PROTOCOLS = DATA / "protocols"
GENERATED = ROOT / "generated"
AS_OF = "2026-07-13"


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def load_protocols() -> list[dict[str, Any]]:
    records = [load_json(path) for path in sorted(PROTOCOLS.glob("*.json"))]
    return sorted(records, key=lambda item: item["id"])


def load_supporting(name: str, key: str) -> list[dict[str, Any]]:
    return load_json(DATA / name)[key]


def provider_map() -> dict[str, dict[str, Any]]:
    return {item["id"]: item for item in load_supporting("providers.json", "providers")}


def source_map() -> dict[str, dict[str, Any]]:
    return {item["id"]: item for item in load_supporting("sources.json", "sources")}


def audit_map() -> dict[str, dict[str, Any]]:
    return {item["id"]: item for item in load_supporting("audits.json", "audits")}


def humanize(value: str) -> str:
    return value.replace("_", " ")


def markdown_escape(value: Any) -> str:
    return str(value).replace("|", "\\|").replace("\n", " ")


def markdown_table(headers: list[str], rows: Iterable[Iterable[Any]]) -> str:
    lines = [
        "| " + " | ".join(markdown_escape(header) for header in headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
    ]
    lines.extend("| " + " | ".join(markdown_escape(value) for value in row) + " |" for row in rows)
    return "\n".join(lines)


def csv_text(headers: list[str], rows: Iterable[Iterable[Any]]) -> str:
    output = io.StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(headers)
    writer.writerows(rows)
    return output.getvalue()


def record_row(record: dict[str, Any], providers: dict[str, dict[str, Any]]) -> list[str]:
    return [
        record["id"],
        record["name"],
        providers[record["provider_id"]]["name"],
        record["scope"],
        record["kind"],
        record["status"],
        record["transparency"]["source_status"],
        record["verification"]["audit_status"],
        record["technical"]["post_quantum"]["status"],
        ";".join(record["purposes"]),
        ";".join(record["availability"]["platforms"]),
        record["maintenance"]["next_review_due"],
        record["summary"],
    ]


def count_field(records: Iterable[dict[str, Any]], getter) -> dict[str, int]:
    return dict(sorted(Counter(getter(record) for record in records).items()))


def count_multi(records: Iterable[dict[str, Any]], getter) -> dict[str, int]:
    counts: Counter[str] = Counter()
    for record in records:
        counts.update(getter(record))
    return dict(sorted(counts.items()))


def percentage(numerator: int, denominator: int) -> float:
    return round((100 * numerator / denominator), 1) if denominator else 0.0


def compute_statistics(records: list[dict[str, Any]]) -> dict[str, Any]:
    core = [record for record in records if record["scope"] == "core"]
    adjacent = [record for record in records if record["scope"] == "adjacent"]
    dedicated = sum(record["verification"]["audit_status"] == "published_dedicated" for record in core)
    open_or_partial = sum(record["transparency"]["source_status"] in {"full", "partial"} for record in core)
    pq = sum(record["technical"]["post_quantum"]["status"] in {"production", "optional", "claimed"} for record in core)
    as_of_date = date.fromisoformat(AS_OF)
    due_dates = [date.fromisoformat(record["maintenance"]["next_review_due"]) for record in records]
    return {
        "as_of": AS_OF,
        "counting_policy": "Core-only for headline protocol statistics; adjacent technologies are reported separately.",
        "totals": {
            "all_records": len(records),
            "core_records": len(core),
            "adjacent_records": len(adjacent),
            "providers": len({record["provider_id"] for record in records}),
        },
        "core_rates": {
            "published_dedicated_audit": {"count": dedicated, "percent": percentage(dedicated, len(core))},
            "full_or_partial_source": {"count": open_or_partial, "percent": percentage(open_or_partial, len(core))},
            "post_quantum_production_optional_or_claimed": {"count": pq, "percent": percentage(pq, len(core))},
        },
        "all_records_by_scope": count_field(records, lambda item: item["scope"]),
        "core_by_kind": count_field(core, lambda item: item["kind"]),
        "core_by_status": count_field(core, lambda item: item["status"]),
        "core_by_rollout": count_field(core, lambda item: item["availability"]["rollout"]),
        "core_by_provider": count_field(core, lambda item: item["provider_id"]),
        "core_by_source_status": count_field(core, lambda item: item["transparency"]["source_status"]),
        "core_by_audit_status": count_field(core, lambda item: item["verification"]["audit_status"]),
        "core_by_post_quantum_status": count_field(core, lambda item: item["technical"]["post_quantum"]["status"]),
        "core_by_purpose": count_multi(core, lambda item: item["purposes"]),
        "core_by_platform": count_multi(core, lambda item: item["availability"]["platforms"]),
        "all_by_maintenance_status": count_field(records, lambda item: item["maintenance"]["status"]),
        "review_schedule": {
            "overdue": sum(value < as_of_date for value in due_dates),
            "due_within_30_days": sum(as_of_date <= value <= as_of_date + timedelta(days=30) for value in due_dates),
            "due_within_90_days": sum(as_of_date <= value <= as_of_date + timedelta(days=90) for value in due_dates),
        },
    }
