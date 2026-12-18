# VPN Protocol Registry

An evidence-led registry of VPN-provider-developed tunnel protocols, branded
protocol variants, obfuscation transports, implementations, and adjacent
defense layers.

The project is designed as a neutral source of structured facts for
researchers, journalists, engineers, and other downstream users. It separates
vendor claims from independently published evidence and keeps unlike
technologies in separate classes so that comparisons and statistics remain
meaningful.

## Current release

[VPN Protocol Registry v0.3.0](https://github.com/steveprice-dev/vpn-protocol-registry/releases/tag/v0.3.0)

- Dataset date: **2026-12-18** (Dausos review only, see individual verification dates)
- Records: **25** across core and adjacent scopes
- Canonical format: one JSON file per technology
- Human-readable outputs: generated Markdown dossiers and comparison tables
- Machine-readable outputs: JSON and CSV
- Runtime: Python 3 standard library; no package installation required

See [generated/statistics.md](generated/statistics.md) for computed coverage,
[generated/protocols.md](generated/protocols.md) for the master table, and
[docs/population-guide.md](docs/population-guide.md) for the work needed to
expand and refresh the registry.

The [baseline findings](docs/baseline-findings.md) explain the most important
classification corrections and newly identified technologies. The
[editorial guide](docs/editorial-guide.md) shows how to cite and qualify the
data in reporting.

## What is included

The core scope covers publicly documented, provider-developed or
provider-branded technologies that are presented as an alternative to a
standard VPN tunnel. Adjacent records cover technologies frequently confused
with protocols:

- full tunnel protocols;
- variants of WireGuard, OpenVPN, or another base protocol;
- branded protocol stacks;
- obfuscation transports;
- protocol implementations;
- traffic-analysis defenses;
- transport accelerators; and
- cryptographic extensions.

Standard protocols such as WireGuard, OpenVPN, IKEv2/IPsec, and SSTP are
reference technologies, not registry subjects, unless a provider materially
modifies or brands a layer around them.

The precise inclusion rules and boundary cases are in
[docs/scope-and-inclusion.md](docs/scope-and-inclusion.md).

## Evidence model

Every material record has:

1. an explicit technology class;
2. a maintenance and rollout state;
3. a transparency state;
4. a protocol-audit state;
5. source IDs attached to field groups; and
6. a verification date and next-review date.

`no_public_protocol_audit_found` is not the same as "never audited." It means
the maintainers searched the documented source classes and did not find a
public protocol-level report by the verification date. Other unsupported
fields remain `unknown`. Vendor performance and security claims remain labeled
as claims unless independently tested within a matching scope.

The project never treats an app audit, infrastructure audit, or no-logs
assessment as a protocol audit. See
[docs/evidence-policy.md](docs/evidence-policy.md).

## Repository map

```text
data/
  protocols/          Canonical one-record-per-file protocol data
  providers.json      Provider and developer entities
  audits.json         Normalized public audit records
  sources.json        Source register and provenance metadata
  research-status.json Inclusion, consolidation, exclusion, and watchlist ledger
docs/                 Scope, method, field guide, and maintenance handbook
generated/
  dossiers/           One generated Markdown dossier per record
  *.md                Master tables and statistics
  protocols.csv       Flat analytical export
schema/                JSON Schemas
scripts/               Validation, generation, querying, link checks, snapshots
snapshots/             Dated immutable exports
```

Canonical data lives only under `data/`. Files under `generated/` and
`snapshots/` must not be hand-edited.

## Quick start

```bash
make check
python3 scripts/query.py --core-only --format table
python3 scripts/query.py --purpose restricted_networks --audit-status published_dedicated
python3 scripts/query.py --source-status full --format csv
python3 scripts/stats.py
```

Useful maintenance commands:

```bash
make build
make review
python3 scripts/check_sources.py --json > source-health.json
python3 scripts/snapshot.py 2026-12-18
```

Filtering and counting rules are documented in
[docs/querying-and-statistics.md](docs/querying-and-statistics.md).

## Accuracy and limitations

This registry records what can be supported by public evidence as of a stated
date. It cannot prove the absence of private code, unpublished audits, silent
rollouts, or vendor-side changes. Closed implementations cannot be reproduced
from public material. Public audits establish evidence about a defined version
and scope, not a permanent security guarantee.

Corrections are welcome. A correction should cite the strongest available
source and identify the exact affected field; see [CONTRIBUTING.md](CONTRIBUTING.md).

## Authorship, reuse, and citation

The registry is authored and maintained by **Steve Price**
([ORCID](https://orcid.org/0009-0009-6603-6878),
[`steveprice-dev`](https://github.com/steveprice-dev)). When using the data or
methodology in reporting or research, credit Steve Price and cite the exact
release or dated snapshot consulted.

Data and original prose are licensed under CC BY 4.0. Scripts are licensed
under MIT. Third-party sources retain their own rights and are linked, not
republished. Machine-readable citation metadata is provided in
[CITATION.cff](CITATION.cff).

Published work that substantively cites or reuses the registry is recorded in
[docs/downstream-uses.md](docs/downstream-uses.md). This separate ledger is not
an evidence source and does not imply endorsement.
