# Querying and statistics

## Filtering

`scripts/query.py` filters canonical records without external dependencies.

```bash
# Core records intended for restricted networks
python3 scripts/query.py --core-only --purpose restricted_networks

# Publicly inspectable implementations
python3 scripts/query.py --source-status full --format table

# Dedicated public protocol audits
python3 scripts/query.py --audit-status published_dedicated

# Beta or limited rollouts
python3 scripts/query.py --status beta --format json

# Technologies available on Android
python3 scripts/query.py --platform android --format csv

# Multiple filters are ANDed
python3 scripts/query.py --core-only --purpose post_quantum \
  --audit-status published_dedicated --format table
```

Use `--list-values` to inspect controlled values and `--help` for every
filter. Table output is for reading; JSON/CSV are stable integration formats.

## Statistics

```bash
python3 scripts/stats.py
```

The statistics output includes:

- total, core, and adjacent records;
- counts by kind, maintenance, rollout, source, and audit status;
- purpose and platform counts;
- post-quantum status;
- public-source and dedicated-audit coverage with explicit denominators; and
- records due for review within 30 and 90 days, plus overdue records.

## Interpretation rules

1. Use core-only totals when answering "how many alternative provider
   protocols are tracked?"
2. Split tunnel protocols, variants, stacks, and obfuscation transports when
   technical novelty matters.
3. Never count audit records as audited providers without deduplicating.
4. Do not combine `published_related` with `published_dedicated` unless the
   label says "any related public audit."
5. Do not convert `no_public_protocol_audit_found` to "not audited."
6. Treat performance and post-quantum statements according to `claim_status`.
7. State the dataset `as_of` date and denominator with published percentages.

## Flat CSV

`generated/protocols.csv` intentionally flattens lists with semicolons. It is
convenient for spreadsheets and dataframe tools, but canonical detail and
claim-level evidence remain in JSON.
