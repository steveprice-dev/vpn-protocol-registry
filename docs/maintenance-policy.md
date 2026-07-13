# Maintenance policy

## Cadence

| Trigger | Action |
|---|---|
| Monthly | Run source health check and review queue |
| Quarterly | Re-verify every core record |
| Every 180 days | Re-verify stable adjacent records |
| New launch, audit, source release, major app rollout, deprecation | Review immediately |
| Broken or redirected source | Locate canonical replacement and archive metadata |

Beta technologies receive a 30- to 60-day review interval.

## Review procedure

1. Run `make review`.
2. Open the official support/technical page and check current availability.
3. Check the provider trust center and likely auditors for a new report.
4. Check source repositories for releases, archival, license, or ownership
   changes.
5. Search for independent testing or corrections since the prior review.
6. Update facts and `last_verified`; update `latest_material_update` only for a
   substantive change.
7. Add any new source, audit, or candidate disposition.
8. Run `make build && make check`.
9. Inspect table/statistics diffs for unintended denominator changes.
10. Add a changelog entry and commit the review as one scoped change.

## Scheduled automation

The monthly workflow checks source reachability, prints the review queue, and
uploads a machine-readable health report. It does not automatically rewrite
facts. A redirect, 403, or timeout requires human review; automated link status
cannot establish that a claim is still true.

The validation workflow checks every proposed change and rejects stale
generated output or broken internal references.

## Archiving and snapshots

Create a dated snapshot after a material release:

```bash
python3 scripts/snapshot.py YYYY-MM-DD
```

Snapshots are immutable. If an error is discovered, fix canonical data and make
a new snapshot; do not silently rewrite a previously cited snapshot.

## Ownership handoff

A maintainer should be able to resume by reading, in order:

1. `README.md`;
2. `docs/evidence-policy.md`;
3. `docs/population-guide.md`;
4. `data/research-status.json`; and
5. output from `make review`.
