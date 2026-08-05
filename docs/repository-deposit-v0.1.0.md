# Repository deposit metadata for v0.1.0

This crosswalk keeps metadata consistent when the immutable v0.1.0 release
assets are archived in research-data repositories. It describes the existing
release; it does not create a new dataset version.

## Canonical metadata

| Field | Value |
| --- | --- |
| Title | VPN Protocol Registry v0.1.0 |
| Resource type | Dataset |
| Version | 0.1.0 |
| Publication date | 2026-07-13 |
| Creator | Steve Price |
| ORCID | https://orcid.org/0009-0009-6603-6878 |
| Affiliation | None; independent researcher |
| Language | English |
| License | Creative Commons Attribution 4.0 International (CC BY 4.0) |
| Source release | https://github.com/steveprice-dev/vpn-protocol-registry/releases/tag/v0.1.0 |
| Source repository | https://github.com/steveprice-dev/vpn-protocol-registry |

## Description

VPN Protocol Registry v0.1.0 is an evidence-led dataset of
VPN-provider-developed tunnel protocols, branded protocol variants,
obfuscation transports, implementations, and adjacent technologies, current to
13 July 2026. It contains 24 structured records across 18 provider
organizations: 20 core protocol, variant, stack, or obfuscation records and 4
separately classified adjacent technologies. The release distinguishes vendor
claims from independently published evidence and records technology class,
deployment state, transparency, protocol-assessment status, platform support,
documented purposes, post-quantum status, provenance, and review dates. The
release provides JSON and CSV data, computed statistics, and the research and
classification methodology. It is intended for reproducible analysis,
journalism, engineering, and comparative research; it is not a provider or
protocol ranking.

## Keywords

- VPN
- network protocols
- VPN security
- cybersecurity
- protocol analysis
- censorship circumvention
- network privacy
- open data

## Release files

Deposit the six files attached to the v0.1.0 GitHub release without modifying
their contents or names:

| File | Description |
| --- | --- |
| `protocols.json` | Canonical dated JSON snapshot containing 24 records |
| `protocols.csv` | Flat analytical export |
| `statistics.json` | Machine-readable computed statistics |
| `statistics.md` | Human-readable statistics and interpretation limits |
| `methodology.md` | Research, normalization, verification, and counting methodology |
| `CHANGELOG.md` | Release history |

## Repository field mapping

### Zenodo

- Resource type: Dataset
- Creator: Steve Price, linked to ORCID `0009-0009-6603-6878`
- Publication date: `2026-07-13`
- Version: `0.1.0`
- License: `CC BY 4.0`
- Related identifier: source release URL, relation `IsIdenticalTo`
- Related identifier: source repository URL, relation `IsSupplementedBy`

Reserve the version DOI before publication if it needs to appear in supporting
material. Publish the files as a version-specific record and retain Zenodo's
concept DOI for citations that should resolve to the latest future version.

### Harvard Dataverse

- Subject: Computer and Information Science
- Author: Steve Price
- Author identifier scheme: ORCID
- Author identifier: `0009-0009-6603-6878`
- Description: use the canonical description above
- Production date: `2026-07-13`
- Kind of data: JSON and CSV research dataset with supporting documentation
- License: explicitly select `CC BY 4.0`; do not accept a default CC0 waiver
- Other identifier or related material: source release URL

### IEEE DataPort

- Dataset title, author, ORCID, description, version, date, keywords, and source
  release should match the canonical metadata above.
- Select an open-data license compatible with `CC BY 4.0` and preserve Steve
  Price's attribution requirement.
- Use Computer Science / Communications and Networking subject categories when
  the submission form requests taxonomy terms.

## Multiple-DOI policy

Use the first repository DOI as the preferred version DOI. If additional
repositories mint identifiers for byte-identical mirrors, add the preferred
DOI to their related-identifier metadata and cross-link the mirror DOIs where
the repositories permit metadata edits. Keep the same title, version, creator,
date, description, license, and files everywhere. DOI URLs resolve through
`https://doi.org/`; DOI.org itself is not a deposit service.

Only the preferred DOI should be featured on the author's ORCID record. Other
repository sources may be grouped with that work if their metadata and
identifiers are linked consistently.

## DataONE discovery

DataONE does not accept a direct deposit. A record appears in its catalog only
after publication in a DataONE member repository whose scope and submission
policy accept the dataset. Do not select an environmental or disciplinary
member repository solely to obtain DataONE indexing.
