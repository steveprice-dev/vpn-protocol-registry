#!/usr/bin/env python3
"""List due and upcoming protocol reviews."""

from __future__ import annotations

import argparse
from datetime import date, timedelta

from common import AS_OF, load_protocols, markdown_table


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--on", default=AS_OF, help="Reference date (YYYY-MM-DD)")
    parser.add_argument("--window", type=int, default=90, help="Include items due within this many days")
    args = parser.parse_args()
    reference = date.fromisoformat(args.on)
    cutoff = reference + timedelta(days=args.window)
    rows = []
    for record in load_protocols():
        due = date.fromisoformat(record["maintenance"]["next_review_due"])
        if due <= cutoff:
            state = "overdue" if due < reference else "due" if due == reference else "upcoming"
            rows.append((due, [record["id"], record["name"], record["scope"], record["maintenance"]["status"], str(due), state, (due - reference).days]))
    rows.sort(key=lambda item: (item[0], item[1][0]))
    print(markdown_table(["ID", "Name", "Scope", "Maintenance", "Due", "State", "Days"], [row for _, row in rows]))
    print(f"\n{len(rows)} review(s) through {cutoff}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
