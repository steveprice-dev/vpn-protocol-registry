#!/usr/bin/env python3
"""Filter registry records and emit table, JSON, or CSV."""

from __future__ import annotations

import argparse
import json
import sys

from common import csv_text, humanize, load_protocols, markdown_table, provider_map, record_row


FILTERS = {
    "provider": lambda r: r["provider_id"],
    "scope": lambda r: r["scope"],
    "kind": lambda r: r["kind"],
    "status": lambda r: r["status"],
    "source_status": lambda r: r["transparency"]["source_status"],
    "audit_status": lambda r: r["verification"]["audit_status"],
    "maintenance": lambda r: r["maintenance"]["status"],
    "pq": lambda r: r["technical"]["post_quantum"]["status"],
}


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--provider", action="append")
    result.add_argument("--scope", action="append", choices=["core", "adjacent"])
    result.add_argument("--core-only", action="store_true")
    result.add_argument("--kind", action="append")
    result.add_argument("--status", action="append")
    result.add_argument("--purpose", action="append")
    result.add_argument("--platform", action="append")
    result.add_argument("--source-status", action="append")
    result.add_argument("--audit-status", action="append")
    result.add_argument("--maintenance", action="append")
    result.add_argument("--pq", action="append")
    result.add_argument("--format", choices=["table", "json", "csv"], default="table")
    result.add_argument("--list-values", action="store_true", help="List filter vocabulary and exit")
    return result


def main() -> int:
    args = parser().parse_args()
    records = load_protocols()
    if args.list_values:
        values = {name: sorted({getter(record) for record in records}) for name, getter in FILTERS.items()}
        values["purpose"] = sorted({value for record in records for value in record["purposes"]})
        values["platform"] = sorted({value for record in records for value in record["availability"]["platforms"]})
        print(json.dumps(values, indent=2))
        return 0
    if args.core_only:
        records = [record for record in records if record["scope"] == "core"]
    for argument, getter in FILTERS.items():
        selected = getattr(args, argument)
        if selected:
            allowed = set(selected)
            records = [record for record in records if getter(record) in allowed]
    if args.purpose:
        required = set(args.purpose)
        records = [record for record in records if required <= set(record["purposes"])]
    if args.platform:
        required = set(args.platform)
        records = [record for record in records if required <= set(record["availability"]["platforms"])]

    providers = provider_map()
    headers = ["ID", "Name", "Provider", "Scope", "Kind", "Status", "Source", "Audit", "PQ", "Purposes", "Platforms", "Next review", "Summary"]
    rows = [record_row(record, providers) for record in records]
    if args.format == "json":
        print(json.dumps(records, indent=2, ensure_ascii=False))
    elif args.format == "csv":
        sys.stdout.write(csv_text(headers, rows))
    else:
        compact_headers = ["ID", "Name", "Provider", "Scope", "Kind", "Status", "Source", "Audit", "PQ", "Next review"]
        compact_rows = [[row[index] for index in (0, 1, 2, 3, 4, 5, 6, 7, 8, 11)] for row in rows]
        print(markdown_table(compact_headers, compact_rows))
        print(f"\n{len(records)} record(s)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
