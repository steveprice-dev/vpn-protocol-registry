# Repository deposit metadata for v0.2.0

This crosswalk describes the immutable v0.2.0 release assets for research-data
repositories. It does not change or replace the archived v0.1.0 files.

## Canonical metadata

| Field | Value |
| --- | --- |
| Title | VPN Protocol Registry v0.2.0 |
| Resource type | Dataset |
| Version | 0.2.0 |
| Publication date | 2026-08-14 |
| Creator | Steve Price |
| ORCID | https://orcid.org/0009-0009-6603-6878 |
| Affiliation | None; independent researcher |
| Language | English |
| License | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| Version DOI | https://doi.org/10.5281/zenodo.21978759 |
| Concept DOI | https://doi.org/10.5281/zenodo.21813596 |
| Source release | https://github.com/steveprice-dev/vpn-protocol-registry/releases/tag/v0.2.0 |
| Source repository | https://github.com/steveprice-dev/vpn-protocol-registry |

## Description

VPN Protocol Registry v0.2.0 is an evidence-led dataset of
VPN-provider-developed tunnel protocols, branded variants, obfuscation
transports, implementations, and adjacent technologies, current to 14 August
2026. It contains 25 structured records across 18 provider organizations: 20
core records and 5 separately classified adjacent technologies. This release
adds Proton Protocols (ProTUN) as a Rust WireGuard implementation rather than a
new wire protocol and updates Proton Stealth's platform and source evidence.
The registry records technology class, deployment state, transparency,
protocol-assessment status, platform support, documented purposes,
post-quantum status, provenance, and review dates. It is not a provider or
protocol ranking.

## Release files

Deposit these six files from the v0.2.0 GitHub release without modifying their
contents or names:

| File | Description |
| --- | --- |
| `protocols.json` | Canonical dated JSON snapshot containing 25 records |
| `protocols.csv` | Flat analytical export |
| `statistics.json` | Machine-readable computed statistics |
| `statistics.md` | Human-readable statistics and interpretation limits |
| `methodology.md` | Research, normalization, verification, and counting methodology |
| `CHANGELOG.md` | Release history |

## Published deposit

Zenodo published this release on 17 August 2026 as version-specific record
[`10.5281/zenodo.21978759`](https://doi.org/10.5281/zenodo.21978759). The
concept DOI [`10.5281/zenodo.21813596`](https://doi.org/10.5281/zenodo.21813596)
represents all registry versions and resolves to the latest one. The record
uses version `0.2.0`, publication date `2026-08-14`, Steve Price's ORCID, and
the CC BY 4.0 license. Keep the v0.1.0 deposit and DOI intact as a separate
immutable version.
