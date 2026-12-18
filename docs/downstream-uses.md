# Downstream uses

This ledger records published work that substantively uses or cites the VPN
Protocol Registry. It is separate from the evidence source register:

- an entry here does not support a factual claim in the registry;
- inclusion does not imply endorsement of a publisher, article, or conclusion;
- entries should identify the exact registry release or dated snapshot used; and
- corrections to an entry do not require a dataset version change.

## Inclusion criteria

A work may be listed when its public page can be verified and it does at least
one of the following:

1. cites a versioned registry release or dated snapshot;
2. derives a table, statistic, classification, or other analysis from registry
   data; or
3. applies the registry methodology to a substantive published investigation.

Record the publisher, author, original publication date, registry basis,
relationship type, and date last checked. Use `derived analysis`, `data reuse`,
`methodology reuse`, or `citation only` as the relationship type. Prefer the
publisher's canonical URL and link the immutable registry release or snapshot.

## Publications

| Publication | Publisher | Author | Published | Registry basis | Relationship | Last checked |
|---|---|---|---|---|---|---|
| [Surfshark makes its Dausos VPN protocol open source](https://dovpn.com/surfshark-dausos-open-source/) | DoVPN | Steve Price | 2026-12-18 | [v0.3.0](https://github.com/steveprice-dev/vpn-protocol-registry/releases/tag/v0.3.0) | Derived analysis. The article explains how publishing the client and server code changed the Dausos classification. | 2026-12-18 |
| [VPN Protocol Transparency Report 2026](https://dovpn.com/research/vpn-protocol-transparency-2026/) | DoVPN | Steve Price | 2026-08-08 | [v0.1.0](https://github.com/steveprice-dev/vpn-protocol-registry/releases/tag/v0.1.0) | Derived analysis and data reuse. The report and downloads preserve the July findings. A separate December update explains the Dausos release. | 2026-12-18 |
| [Which VPN protocol should you use? 20 provider technologies compared](https://dovpn.com/research/vpn-protocol-comparison/) | DoVPN | Steve Price | 2026-07-13 | [v0.3.0](https://github.com/steveprice-dev/vpn-protocol-registry/releases/tag/v0.3.0), 20 core records | Derived analysis and data reuse. The comparison and selector use the December Dausos review and the August records for the other 19 technologies. | 2026-12-18 |

## Maintenance

Check entries during a release review or at least annually. Confirm that the
publication still resolves, the attribution remains visible, and the stated
release or snapshot still matches the published analysis. Preserve the
original publication date; update only `Last checked` for a routine link and
attribution review.
