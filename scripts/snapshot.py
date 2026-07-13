#!/usr/bin/env python3
"""Create a reproducible dated snapshot from the current canonical data."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from common import AS_OF, DATA, ROOT, compute_statistics, csv_text, load_protocols, provider_map, record_row


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot_date", nargs="?", default=AS_OF)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    target = ROOT / "snapshots" / args.snapshot_date
    if target.exists() and any(target.iterdir()) and not args.force:
        parser.error(f"snapshot already exists: {target}; use --force to regenerate")
    target.mkdir(parents=True, exist_ok=True)
    records = load_protocols()
    providers = provider_map()
    headers = ["id", "name", "provider", "scope", "kind", "status", "source_status", "audit_status", "post_quantum_status", "purposes", "platforms", "next_review_due", "summary"]
    (target / "protocols.json").write_text(json.dumps(records, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (target / "protocols.csv").write_text(csv_text(headers, [record_row(record, providers) for record in records]), encoding="utf-8")
    (target / "statistics.json").write_text(json.dumps(compute_statistics(records), indent=2, sort_keys=True) + "\n", encoding="utf-8")
    inputs = sorted(DATA.glob("*.json")) + sorted((DATA / "protocols").glob("*.json"))
    manifest = {"snapshot_date": args.snapshot_date, "registry_as_of": AS_OF, "files": {str(path.relative_to(ROOT)): digest(path) for path in inputs}}
    (target / "manifest.json").write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Created snapshot {target.relative_to(ROOT)} with {len(records)} records.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
